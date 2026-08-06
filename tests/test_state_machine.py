"""State machine tests."""

from engine.state_machine import ScannerState
from schemas.schemas import CoinSignalState


def test_state_machine_initial_state():
    """Test that new coins start in IDLE state."""
    state = ScannerState("TEST")
    assert state.state == CoinSignalState.IDLE
    assert state.signal_time is None
    assert state.previous_high == 0.0


def test_state_machine_idle_to_red_detected():
    """Test transition from IDLE/WAITING_RED to RED_DETECTED on Red GCDW."""
    state = ScannerState("TEST")

    # Start in IDLE
    assert state.state == CoinSignalState.IDLE

    # Process a red candle
    state.process_new_candle(
        close_price=100.0,
        high_price=105.0,
        gcdw_color="Red",
        sar_value=95.0,
        ichimoku_cloud_top=100.0,
        ichimoku_cloud_bottom=90.0
    )

    # Should transition to RED_DETECTED
    assert state.state == CoinSignalState.RED_DETECTED


def test_state_machine_red_detected_to_setup_phase():
    """Test transition from RED_DETECTED to SETUP_PHASE on Green GCDW after Red."""
    state = ScannerState("TEST")
    state.state = CoinSignalState.RED_DETECTED

    # Process a green candle after red
    state.process_new_candle(
        close_price=105.0,
        high_price=110.0,
        gcdw_color="Green",
        sar_value=100.0,
        ichimoku_cloud_top=100.0,
        ichimoku_cloud_bottom=90.0
    )

    # Should transition to SETUP_PHASE
    assert state.state == CoinSignalState.SETUP_PHASE
    # Previous high should be set to the high of the green candle
    assert state.previous_high == 110.0


def test_state_machine_setup_phase_to_signal_active():
    """Test transition from SETUP_PHASE to SIGNAL_ACTIVE on SAR+Cloud overlap."""
    state = ScannerState("TEST")
    state.state = CoinSignalState.SETUP_PHASE
    state.previous_high = 100.0  # Set from previous transition

    # Process a candle with SAR overlapping cloud (bearish SAR within cloud)
    state.process_new_candle(
        close_price=100.0,
        high_price=110.0,
        gcdw_color="Green",  # Must stay green
        sar_value=95.0,      # SAR within cloud (90-100) and above price (bearish)
        ichimoku_cloud_top=100.0,
        ichimoku_cloud_bottom=90.0
    )

    # Should transition to SIGNAL_ACTIVE
    assert state.state == CoinSignalState.SIGNAL_ACTIVE
    assert state.signal_time is not None


def test_state_machine_signal_active_invalidation_price_break():
    """Test INVALIDATION CONDITION 1: Price breaks above previous high."""
    state = ScannerState("TEST")
    state.state = CoinSignalState.SIGNAL_ACTIVE
    state.previous_high = 100.0  # Set from setup

    # Process a candle that breaks above previous high
    state.process_new_candle(
        close_price=105.0,  # Above previous high of 100.0
        high_price=110.0,
        gcdw_color="Green",
        sar_value=95.0,
        ichimoku_cloud_top=100.0,
        ichimoku_cloud_bottom=90.0
    )

    # Should reset to IDLE due to invalidation
    assert state.state == CoinSignalState.IDLE
    assert state.signal_time is None
    assert state.previous_high == 0.0


def test_state_machine_signal_active_invalidation_new_gcdw_cycle():
    """Test INVALIDATION CONDITION 2: New GCDW cycle (Green -> Red)."""
    state = ScannerState("TEST")
    state.state = CoinSignalState.SIGNAL_ACTIVE
    state.previous_high = 100.0

    # Process a candle that shows Red after Green (new cycle)
    state.process_new_candle(
        close_price=95.0,
        high_price=100.0,
        gcdw_color="Red",  # Green -> Red indicates new cycle
        sar_value=90.0,
        ichimoku_cloud_top=100.0,
        ichimoku_cloud_bottom=90.0
    )

    # Should reset to IDLE due to invalidation
    assert state.state == CoinSignalState.IDLE
    assert state.signal_time is None
    assert state.previous_high == 0.0


def test_state_machine_setup_phase_green_to_red_reverts():
    """Test that Green->Red in SETUP_PHASE reverts to RED_DETECTED (not full reset)."""
    state = ScannerState("TEST")
    state.state = CoinSignalState.SETUP_PHASE
    state.previous_high = 100.0

    # Process a red candle (green -> red) while in setup phase
    state.process_new_candle(
        close_price=95.0,
        high_price=100.0,
        gcdw_color="Red",  # Green -> Red
        sar_value=90.0,
        ichimoku_cloud_top=100.0,
        ichimoku_cloud_bottom=90.0
    )

    # Should revert to RED_DETECTED, not full reset
    assert state.state == CoinSignalState.RED_DETECTED
    # Note: We keep processing this candle, so it might trigger another transition


def test_state_machine_stays_in_waiting_red_on_non_red():
    """Test that non-red candles keep us in WAITING_RED/IDLE state."""
    state = ScannerState("TEST")

    # Test from IDLE
    state.state = CoinSignalState.IDLE
    state.process_new_candle(
        close_price=100.0,
        high_price=105.0,
        gcdw_color="Green",  # Not red
        sar_value=95.0,
        ichimoku_cloud_top=100.0,
        ichimoku_cloud_bottom=90.0
    )
    assert state.state == CoinSignalState.WAITING_RED

    # Test from WAITING_RED
    state.process_new_candle(
        close_price=101.0,
        high_price=106.0,
        gcdw_color="Green",  # Still not red
        sar_value=96.0,
        ichimoku_cloud_top=101.0,
        ichimoku_cloud_bottom=91.0
    )
    assert state.state == CoinSignalState.WAITING_RED


def test_state_machine_no_signal_green_without_preceding_red():
    """Test that green without preceding red doesn't trigger signal."""
    state = ScannerState("TEST")
    state.state = CoinSignalState.WAITING_RED  # Waiting for first red

    # Process a green candle (no preceding red)
    state.process_new_candle(
        close_price=105.0,
        high_price=110.0,
        gcdw_color="Green",
        sar_value=100.0,
        ichimoku_cloud_top=105.0,
        ichimoku_cloud_bottom=95.0
    )

    # Should remain in WAITING_RED, not progress to SETUP_PHASE
    assert state.state == CoinSignalState.WAITING_RED


def test_state_machine_sar_cloud_overlap_logic():
    """Test SAR cloud overlap detection logic."""
    state = ScannerState("TEST")
    state.state = CoinSignalState.SETUP_PHASE
    state.previous_high = 100.0

    # Case 1: SAR within cloud, bearish (above price) -> should trigger signal
    state.process_new_candle(
        close_price=95.0,
        high_price=100.0,
        gcdw_color="Green",
        sar_value=97.5,  # Within cloud (90-110) and above price (95) -> bearish
        ichimoku_cloud_top=110.0,
        ichimoku_cloud_bottom=90.0
    )
    assert state.state == CoinSignalState.SIGNAL_ACTIVE

    # Reset for next test
    state = ScannerState("TEST")
    state.state = CoinSignalState.SETUP_PHASE
    state.previous_high = 100.0

    # Case 2: SAR above cloud, bearish -> should NOT trigger signal
    state.process_new_candle(
        close_price=95.0,
        high_price=100.0,
        gcdw_color="Green",
        sar_value=115.0,  # Above cloud (90-110)
        ichimoku_cloud_top=110.0,
        ichimoku_cloud_bottom=90.0
    )
    assert state.state == CoinSignalState.SETUP_PHASE  # Should not change

    # Reset for next test
    state = ScannerState("TEST")
    state.state = CoinSignalState.SETUP_PHASE
    state.previous_high = 100.0

    # Case 3: SAR below cloud, bullish -> should NOT trigger signal
    state.process_new_candle(
        close_price=95.0,
        high_price=100.0,
        gcdw_color="Green",
        sar_value=85.0,  # Below cloud (90-110)
        ichimoku_cloud_top=110.0,
        ichimoku_cloud_bottom=90.0
    )
    assert state.state == CoinSignalState.SETUP_PHASE  # Should not change