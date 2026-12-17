# Instruction given to the auditor (gpt-6.3-astra, high), protocol 2

Facts given in addition to the packet: Reply shuffles thread messages (the subject may occur in the
header and as a message subject); in Jetchat the typed text stays in the EditText until Send; the emoji
buttons are clickable TextViews; "the emoji panel and the 'Functionality not available' dialog are drawn
over the conversation, so the chat title is visible under them". The last statement was later found to
be wrong for UIAutomator: while the modal dialog is open, UIAutomator does not find the chat title (see
results/fault_detection/fd.jsonl, jetchat_info tests of C1). It is kept here as given; the report
discusses its effect (section 5.5).
