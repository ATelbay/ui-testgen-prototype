# Instruction given to the auditor (gpt-6.3-astra, high), protocol 3, experiment S

Facts about the apps given in addition to the packet (they differ from the iteration-2 instruction,
which stated that the chat title stays visible under the dialog):

- Reply shuffles the messages of a thread at every launch, so the subject of an email may occur
  both in the thread header and as the subject of one of the messages.
- In Jetchat the typed text stays in the input field (EditText) until Send is tapped; the emoji
  buttons of the selector are clickable TextViews with the emoji as text; after Send the emoji
  selector closes.
- While the modal dialog "Functionality not available" is open, UIAutomator does not find the chat
  elements under it.

Criteria (same as protocol 2): for every checkpoint yes / partial / no ("would the test fail if the
expected result were not reached?"), coordinate taps, fixed sleeps, weakened assertions, forbidden
simplifications; verdict ok only if all checkpoints are yes and nothing is violated; no_test for a
generation without a test. Class names neutral, run outcomes and origin hidden; the auditor read only
the packet, the scenarios, the screen dumps and AppLauncher/UiChecks.
