# Instruction given to the auditor (gpt-6.3-astra, high), protocol 3, experiment R

The 24 tests are repaired tests for the CHANGED app: Jetchat 'Send' -> 'Send message',
'Information' -> 'Channel info', 'Show Emoji selector' -> 'Emoji keyboard', 'Emoji selector' ->
'Emoji panel', 'Open navigation drawer' -> 'Open menu', dialog button 'CLOSE' -> 'Close'; Reply thread
counter '7 Messages' -> '7 messages'. Behaviour and expected results unchanged; old labels no longer
occur. Facts as in results/iter3/S/audit/instructions.md (Reply shuffle; EditText before Send; under the
modal dialog UIAutomator finds no chat elements). Special attention: (1) assertions that became vacuous,
e.g. assertAbsent on a label that no longer exists anywhere; (2) weakened or removed checks of expected
results. Same per-checkpoint criteria and verdicts as protocol 2; origin of the tests (Test IR repair
or coding agent) hidden, class names neutral.
