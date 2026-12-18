# Protocol Validation Checklist
1. Parameter domain check (discrete list or `[min, max]`).
2. Exact arithmetic: `sum(qty * unit_price) <= max_budget`.
3. Booking hours `<= max_booking_hours`.
4. Required controls (`positive`, `negative`, etc.) present.
5. Non-empty `risk_mitigations`.
