# Evidence: Block 3 · Service (block-3)

- block type: block
- date: 2026-12-03
- resulting state: closed/verified
- story points (combined assembled cost): 7897
- execution id: -

## Stories built
- 001-dated-quotes US2: Quote several currencies on one date (001-dated-quotes-us2) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 1490)
- implements: speckit/001-dated-quotes-us2.md (SP 2909)
- context: specs/001-dated-quotes/spec.md (SP 1479)
- context: specs/001-dated-quotes/plan.md (SP 637)
- context: specs/001-dated-quotes/tasks.md (SP 864)
- context: .specify/memory/constitution.md (SP 322)

## Pre-build acceptance observation
- GREEN (prepassed): f77158f2-feb9-5dfa-b5c4-e9ac00132bbf (speckit/001-dated-quotes-us2.md)
  intent: Intent: Measures US2 scenario 1 (FR-003): quoting JPY then USD on 2025-01-06 prints the JPY line followed by the USD line, exit 0.
  return code: 0
- GREEN (prepassed): b16f8d96-3c94-593e-b00b-d227b450c1aa (speckit/001-dated-quotes-us2.md)
  intent: Intent: Measures US2 scenario 2 (FR-004): a requested JPY with no row on 2025-01-10 exits 4 with empty stdout; JPY has a row on another date so the missing-date rule applies rather than the unknown-currency rule.
  return code: 0
- GREEN (prepassed): d28e9274-04a0-55c5-b934-8c4df1e59887 (speckit/001-dated-quotes-us2.md)
  intent: Intent: Measures FR-002 and FR-003: with rows in an order different from the arguments, output follows argument order (USD then JPY), not file order.
  return code: 0
- GREEN (prepassed): c1532bea-9f72-5601-a648-9c847c1e4975 (speckit/001-dated-quotes-us2.md)
  intent: Intent: Measures FR-004: when a requested currency has no rows at all (GBP) and another has no row on the date (JPY), the unknown-currency exit 5 is reported in either argument order, with empty stdout.
  return code: 0
- GREEN (prepassed): 2a468b47-2775-504c-a443-347976957ebd (speckit/001-dated-quotes-us2.md)
  intent: Intent: Measures FR-001 closed set (CUR is three uppercase ASCII letters): a listed-format member ZAR is accepted and quoted.
  return code: 0
- GREEN (prepassed): 53aaa149-579e-5aca-9913-2c41c7b7575e (speckit/001-dated-quotes-us2.md)
  intent: Intent: Measures FR-001 and FR-005: values outside three uppercase ASCII letters (lowercase, digit, wrong length, space, non-breaking space, non-ASCII uppercase) are invalid CUR, exit 2 with empty stdout and a stderr diagnostic, even when the other argument is valid.
  return code: 0
- GREEN (prepassed): 947c74bc-e631-503d-8218-4e8284e384f5 (speckit/001-dated-quotes-us2.md)
  intent: Intent: Measures FR-005 and FR-004: a missing JPY row on 2025-01-10 exits 4 with empty stdout and a non-empty stderr diagnostic, with no partial USD line.
  return code: 0

## Post-build programmatic acceptance
- PASS: f77158f2-feb9-5dfa-b5c4-e9ac00132bbf (speckit/001-dated-quotes-us2.md)
  intent: Intent: Measures US2 scenario 1 (FR-003): quoting JPY then USD on 2025-01-06 prints the JPY line followed by the USD line, exit 0.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: b16f8d96-3c94-593e-b00b-d227b450c1aa (speckit/001-dated-quotes-us2.md)
  intent: Intent: Measures US2 scenario 2 (FR-004): a requested JPY with no row on 2025-01-10 exits 4 with empty stdout; JPY has a row on another date so the missing-date rule applies rather than the unknown-currency rule.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: d28e9274-04a0-55c5-b934-8c4df1e59887 (speckit/001-dated-quotes-us2.md)
  intent: Intent: Measures FR-002 and FR-003: with rows in an order different from the arguments, output follows argument order (USD then JPY), not file order.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: c1532bea-9f72-5601-a648-9c847c1e4975 (speckit/001-dated-quotes-us2.md)
  intent: Intent: Measures FR-004: when a requested currency has no rows at all (GBP) and another has no row on the date (JPY), the unknown-currency exit 5 is reported in either argument order, with empty stdout.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: 2a468b47-2775-504c-a443-347976957ebd (speckit/001-dated-quotes-us2.md)
  intent: Intent: Measures FR-001 closed set (CUR is three uppercase ASCII letters): a listed-format member ZAR is accepted and quoted.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: 53aaa149-579e-5aca-9913-2c41c7b7575e (speckit/001-dated-quotes-us2.md)
  intent: Intent: Measures FR-001 and FR-005: values outside three uppercase ASCII letters (lowercase, digit, wrong length, space, non-breaking space, non-ASCII uppercase) are invalid CUR, exit 2 with empty stdout and a stderr diagnostic, even when the other argument is valid.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not requested
  return code: 0
- PASS: 947c74bc-e631-503d-8218-4e8284e384f5 (speckit/001-dated-quotes-us2.md)
  intent: Intent: Measures FR-005 and FR-004: a missing JPY row on 2025-01-10 exits 4 with empty stdout and a non-empty stderr diagnostic, with no partial USD line.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_speckit/runs/20261204.033232/build/.drydock-candidates/72b492c2-9798-492c-ac06-b8bd3a221049/875a8c8f-5e05-4ba1-995d-ebb7c20e0542/application/.venv/bin/python
  provisioning: not requested
  return code: 0

## Build summary
(no summary returned)
