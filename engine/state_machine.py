from typing import Dict, Optional
import logging
from datetime import datetime
from schemas.schemas import CoinSignalState

logger = logging.getLogger("alarttrade.engine")

class ScannerState:
    def __init__(self, symbol: str):
        self.symbol = symbol
        self.state = CoinSignalState.IDLE
        self.last_price = 0.0
        self.previous_high = 0.0
        self.signal_time: Optional[datetime] = None
        self.current_gcdw_color = None
        
    def process_new_candle(self,
                           close_price: float,
                           high_price: float,
                           gcdw_color: str,
                           sar_value: float,
                           ichimoku_cloud_top: float,
                           ichimoku_cloud_bottom: float):
        """
        Process a new 4H candle through the sequential state machine.
        """
        self.last_price = close_price

        # Store previous GCDW color for invalidation check
        previous_gcdw_color = self.current_gcdw_color

        # Invalidation logic
        if self.state == CoinSignalState.SIGNAL_ACTIVE:
            if close_price > self.previous_high:
                logger.info(f"[{self.symbol}] Invalidation (Condition 1): Price broke previous high.")
                self.reset_to_idle()
                return

            # Condition 2: completely new GCDW cycle starts (previous Green → current Red)
            if previous_gcdw_color == "Green" and gcdw_color == "Red":
                logger.info(f"[{self.symbol}] Invalidation (Condition 2): New GCDW cycle formed.")
                self.reset_to_idle()
                # Continue processing as it might be a new valid Red setup

        # Update current GCDW color for next iteration
        self.current_gcdw_color = gcdw_color

        # State Machine Transitions
        if self.state == CoinSignalState.IDLE or self.state == CoinSignalState.WAITING_RED:
            if gcdw_color == "Red":
                self.state = CoinSignalState.RED_DETECTED
                self.previous_high = high_price
                logger.info(f"[{self.symbol}] State -> RED_DETECTED")
            else:
                self.state = CoinSignalState.WAITING_RED

        elif self.state == CoinSignalState.RED_DETECTED:
            # Update highest high during the red phase
            self.previous_high = max(self.previous_high, high_price)
            
            if gcdw_color == "Green":
                self.state = CoinSignalState.SETUP_PHASE
                logger.info(f"[{self.symbol}] State -> SETUP_PHASE (Waiting for SAR + Cloud overlap)")

        elif self.state == CoinSignalState.SETUP_PHASE:
            # Must remain Green. If it goes Red, the setup is broken.
            if gcdw_color == "Red":
                self.state = CoinSignalState.RED_DETECTED
                self.previous_high = high_price
                logger.info(f"[{self.symbol}] Setup broken, reverted to RED_DETECTED")
                return

            # Check overlap: Bearish Parabolic SAR (dots above price) overlapping with Ichimoku Cloud
            # We assume bearish SAR implies sar_value > close_price
            # Overlap with cloud means sar_value is between cloud_bottom and cloud_top
            if sar_value > close_price:
                if min(ichimoku_cloud_bottom, ichimoku_cloud_top) <= sar_value <= max(ichimoku_cloud_bottom, ichimoku_cloud_top):
                    self.state = CoinSignalState.SIGNAL_ACTIVE
                    self.signal_time = datetime.utcnow()
                    logger.info(f"[{self.symbol}] *** SIGNAL TRIGGERED *** State -> SIGNAL_ACTIVE")
                    # Quality analysis and push notifications are handled by the scanner engine
                    # when it detects the state change to SIGNAL_ACTIVE in _process_kline_update

    def reset_to_idle(self):
        self.state = CoinSignalState.IDLE
        self.signal_time = None
        self.previous_high = 0.0
