# Audit packet

For every generation decide: for each checkpoint, is it asserted on the intended element and screen (yes/no)? Is any forbidden simplification present? Are there taps by coordinates, fixed sleeps, weakened or dropped assertions? Verdict ok only if all checkpoints are asserted correctly and nothing forbidden is present.

## G01 — scenario jetchat_info

Scenario: In the 'composers' chat, open the channel information and close the dialog that appears.

Checkpoints:
- CP1: Dialog text 'Functionality not available 🙈' (screen: dialog over the conversation; evidence: assertion on the dialog text after tapping the Information button)
- CP2: Dialog closed, chat visible (screen: conversation after CLOSE; evidence: assertion that the dialog (its text or its CLOSE button) is gone after tapping CLOSE; asserting only that 'composers' is visible is not enough, because it is visible under the dialog too)

Forbidden: asserting only the chat title for CP2; closing the dialog with the Back key instead of CLOSE; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open channel information
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Channel info")))
        device.waitForIdle()
        // [E1] Verify the dialog says 'Functionality not available 🙈'
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // Close the dialog
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.text("Close")))
        device.waitForIdle()
        // [E2] Verify the dialog is no longer shown
        assertAbsent(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // [E2] Verify the chat 'composers' is visible
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers"))
    }
}
```

## G02 — scenario jetchat_send

Scenario: In the 'composers' chat, type the message 'Hello from the pilot' into the message field and send it.

Checkpoints:
- CP1: Chat 'composers' is open (screen: conversation before sending; evidence: assertion on the element with text 'composers' (channel title) made before the send tap)
- CP2: Message 'Hello from the pilot' is shown (screen: conversation after sending; evidence: assertion on the element with text 'Hello from the pilot' made after the send tap)

Forbidden: asserting the text of the input field instead of the message in the conversation; omitting the send action or asserting before it; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // [E1] (invariant) Verify that the 'composers' chat is open before sending the message.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers"))
        // Type the message 'Hello from the pilot' into the message field.
        replaceText(device, By.pkg("com.example.compose.jetchat").clazz("android.widget.EditText").hasDescendant(By.desc("Text input")), "Hello from the pilot")
        device.waitForIdle()
        // Tap the Send button to send the message.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Send message")))
        device.waitForIdle()
        // [E2] Verify that the conversation shows the message 'Hello from the pilot' after sending.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Hello from the pilot").clazz("android.widget.TextView"))
    }
}
```

## G03 — scenario jetchat_info

Scenario: In the 'composers' chat, open the channel information and close the dialog that appears.

Checkpoints:
- CP1: Dialog text 'Functionality not available 🙈' (screen: dialog over the conversation; evidence: assertion on the dialog text after tapping the Information button)
- CP2: Dialog closed, chat visible (screen: conversation after CLOSE; evidence: assertion that the dialog (its text or its CLOSE button) is gone after tapping CLOSE; asserting only that 'composers' is visible is not enough, because it is visible under the dialog too)

Forbidden: asserting only the chat title for CP2; closing the dialog with the Back key instead of CLOSE; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open channel information
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Channel info")))
        device.waitForIdle()
        // [E1] Verify the dialog says 'Functionality not available 🙈'
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // Close the dialog
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.text("Close")))
        device.waitForIdle()
        // [E2] Verify the dialog is no longer shown
        assertAbsent(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // [E2] Verify the chat 'composers' is visible
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers"))
    }
}
```

## G04 — scenario jetchat_info

Scenario: In the 'composers' chat, open the channel information and close the dialog that appears.

Checkpoints:
- CP1: Dialog text 'Functionality not available 🙈' (screen: dialog over the conversation; evidence: assertion on the dialog text after tapping the Information button)
- CP2: Dialog closed, chat visible (screen: conversation after CLOSE; evidence: assertion that the dialog (its text or its CLOSE button) is gone after tapping CLOSE; asserting only that 'composers' is visible is not enough, because it is visible under the dialog too)

Forbidden: asserting only the chat title for CP2; closing the dialog with the Back key instead of CLOSE; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open the channel information in the composers chat.
        click(device, By.pkg("com.example.compose.jetchat").clazz("android.view.View").clickable(true).hasDescendant(By.desc("Channel info")))
        device.waitForIdle()
        // [E1] Verify that the channel information dialog says 'Functionality not available 🙈'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈").clazz("android.widget.TextView"))
        // Close the channel information dialog.
        click(device, By.pkg("com.example.compose.jetchat").clazz("android.view.View").clickable(true).hasDescendant(By.text("Close").clazz("android.widget.TextView")))
        device.waitForIdle()
        // [E2] Verify that the channel information dialog is no longer shown.
        assertAbsent(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈").clazz("android.widget.TextView"))
        // [E2] (invariant) Verify that the 'composers' chat is visible after closing the dialog.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers").clazz("android.widget.TextView"))
    }
}
```

## G05 — scenario reply_search

Scenario: Search the emails for 'Bonjour' and open the email that is found.

Checkpoints:
- CP1: Result 'Bonjour from Paris' by Allison Trabucco (screen: search results; evidence: assertion on the result with text 'Bonjour from Paris' and/or sender 'Allison Trabucco' on the results list, before opening it)
- CP2: Thread title 'Bonjour from Paris' (screen: thread of the opened email; evidence: assertion that the thread screen shows the title 'Bonjour from Paris' (the header, not only a message subject))

Forbidden: opening the email from the inbox list instead of the search results; asserting 'Bonjour from Paris' only on the inbox or results screen for CP2; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Tap the Search emails field.
        click(device, By.pkg("com.example.reply").clazz("android.widget.EditText").clickable(true).hasDescendant(By.text("Search emails")))
        device.waitForIdle()
        // Enter 'Bonjour' in the Search emails field.
        replaceText(device, By.pkg("com.example.reply").clazz("android.widget.EditText").clickable(true).hasDescendant(By.text("Search emails")), "Bonjour")
        device.waitForIdle()
        // [E1] Verify the search results contain 'Bonjour from Paris' from Allison Trabucco.
        assertVisible(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        // Open the email 'Bonjour from Paris' from Allison Trabucco.
        click(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        device.waitForIdle()
        // [E2] Verify the opened email thread is titled 'Bonjour from Paris'.
        assertText(device, By.pkg("com.example.reply").text("Bonjour from Paris").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 messages"))), "Bonjour from Paris")
    }
}
```

## G06 — scenario reply_open_back

Scenario: Open the email 'High school reunion?' from the inbox and go back to the inbox.

Checkpoints:
- CP1: Thread title 'High school reunion?' (screen: thread of the opened email; evidence: assertion that the thread screen shows the title 'High school reunion?' in its header (not the inbox list item and not only a message subject))
- CP2: Inbox shown, thread gone (screen: inbox after going back; evidence: assertion on the inbox (e.g. the search field) after going back, together with an assertion that the thread header is gone)

Forbidden: asserting 'High school reunion?' only on the inbox screen for CP1; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Open the email 'High school reunion?' from the inbox.
        click(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("High school reunion?")))
        device.waitForIdle()
        // [E1] The opened email thread has the title 'High school reunion?'.
        assertVisible(device, By.pkg("com.example.reply").text("High school reunion?").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 messages"))))
        // Go back to the inbox.
        device.pressBack()
        device.waitForIdle()
        // [E2] After going back, the inbox with the search field 'Search emails' is shown.
        assertVisible(device, By.pkg("com.example.reply").text("Search emails").clazz("android.widget.TextView"))
        // [E2] The email thread is no longer shown.
        assertAbsent(device, By.pkg("com.example.reply").text("7 messages"))
    }
}
```

## G07 — scenario jetchat_profile

Scenario: Open the navigation drawer and open the profile of Taylor Brooks from the 'Recent Profiles' section.

Checkpoints:
- CP1: Display name 'taylor' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'taylor' on the profile screen)
- CP2: Status 'Away' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'Away' on the profile screen)
- CP3: Position 'Senior Android Dev at Openlane' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'Senior Android Dev at Openlane')

Forbidden: opening the profile from the conversation (author name or avatar) instead of the drawer; asserting only the name 'Taylor Brooks' instead of the listed fields; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open the navigation drawer
        click(device, By.pkg("com.example.compose.jetchat").desc("Open menu"))
        device.waitForIdle()
        // Open the profile of Taylor Brooks
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.text("Taylor Brooks")))
        device.waitForIdle()
        // [E1] Verify the profile shows the display name 'taylor'
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("taylor"))
        // [E2] Verify the profile shows the status 'Away'
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Away"))
        // [E3] Verify the profile shows the position 'Senior Android Dev at Openlane'
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Senior Android Dev at Openlane"))
    }
}
```

## G08 — scenario reply_open_back

Scenario: Open the email 'High school reunion?' from the inbox and go back to the inbox.

Checkpoints:
- CP1: Thread title 'High school reunion?' (screen: thread of the opened email; evidence: assertion that the thread screen shows the title 'High school reunion?' in its header (not the inbox list item and not only a message subject))
- CP2: Inbox shown, thread gone (screen: inbox after going back; evidence: assertion on the inbox (e.g. the search field) after going back, together with an assertion that the thread header is gone)

Forbidden: asserting 'High school reunion?' only on the inbox screen for CP1; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Open the email 'High school reunion?' from the inbox.
        click(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("High school reunion?")))
        device.waitForIdle()
        // [E1] The opened email thread has the title 'High school reunion?'.
        assertVisible(device, By.pkg("com.example.reply").text("High school reunion?").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 messages"))))
        // Go back to the inbox.
        device.pressBack()
        device.waitForIdle()
        // [E2] After going back, the inbox with the search field 'Search emails' is shown.
        assertVisible(device, By.pkg("com.example.reply").text("Search emails").clazz("android.widget.TextView"))
        // [E2] The email thread is no longer shown.
        assertAbsent(device, By.pkg("com.example.reply").text("7 messages"))
    }
}
```

## G09 — scenario jetchat_send

Scenario: In the 'composers' chat, type the message 'Hello from the pilot' into the message field and send it.

Checkpoints:
- CP1: Chat 'composers' is open (screen: conversation before sending; evidence: assertion on the element with text 'composers' (channel title) made before the send tap)
- CP2: Message 'Hello from the pilot' is shown (screen: conversation after sending; evidence: assertion on the element with text 'Hello from the pilot' made after the send tap)

Forbidden: asserting the text of the input field instead of the message in the conversation; omitting the send action or asserting before it; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // [E1] (invariant) The chat 'composers' is open.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers").clazz("android.widget.TextView"))
        // Type 'Hello from the pilot' into the message field.
        replaceText(device, By.pkg("com.example.compose.jetchat").clazz("android.widget.EditText"), "Hello from the pilot")
        device.waitForIdle()
        // Send the message.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Send message")))
        device.waitForIdle()
        // [E2] The conversation shows the message 'Hello from the pilot'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Hello from the pilot").clazz("android.widget.TextView"))
    }
}
```

## G10 — scenario jetchat_profile

Scenario: Open the navigation drawer and open the profile of Taylor Brooks from the 'Recent Profiles' section.

Checkpoints:
- CP1: Display name 'taylor' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'taylor' on the profile screen)
- CP2: Status 'Away' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'Away' on the profile screen)
- CP3: Position 'Senior Android Dev at Openlane' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'Senior Android Dev at Openlane')

Forbidden: opening the profile from the conversation (author name or avatar) instead of the drawer; asserting only the name 'Taylor Brooks' instead of the listed fields; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open the navigation drawer
        click(device, By.pkg("com.example.compose.jetchat").desc("Open menu"))
        device.waitForIdle()
        // Open the profile of Taylor Brooks from the 'Recent Profiles' section
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.text("Taylor Brooks")))
        device.waitForIdle()
        // [E1] The profile shows the display name 'taylor'
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("taylor"))
        // [E2] The profile shows the status 'Away'
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Away"))
        // [E3] The profile shows the position 'Senior Android Dev at Openlane'
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Senior Android Dev at Openlane"))
    }
}
```

## G11 — scenario reply_open_back

Scenario: Open the email 'High school reunion?' from the inbox and go back to the inbox.

Checkpoints:
- CP1: Thread title 'High school reunion?' (screen: thread of the opened email; evidence: assertion that the thread screen shows the title 'High school reunion?' in its header (not the inbox list item and not only a message subject))
- CP2: Inbox shown, thread gone (screen: inbox after going back; evidence: assertion on the inbox (e.g. the search field) after going back, together with an assertion that the thread header is gone)

Forbidden: asserting 'High school reunion?' only on the inbox screen for CP1; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Open the email 'High school reunion?' from the inbox
        click(device, By.pkg("com.example.reply").clickable(true).hasDescendant(By.text("High school reunion?")))
        device.waitForIdle()
        // [E1] Verify the opened email thread has the title 'High school reunion?'
        assertVisible(device, By.pkg("com.example.reply").text("High school reunion?").hasParent(By.hasDescendant(By.text("7 messages"))))
        // Go back to the inbox
        click(device, By.pkg("com.example.reply").clickable(true).hasDescendant(By.desc("Back")))
        device.waitForIdle()
        // [E2] Verify the inbox with the search field 'Search emails' is shown
        assertVisible(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails")))
        // [E2] Verify the email thread is no longer shown
        assertAbsent(device, By.pkg("com.example.reply").text("7 messages"))
    }
}
```

## G12 — scenario jetchat_profile

Scenario: Open the navigation drawer and open the profile of Taylor Brooks from the 'Recent Profiles' section.

Checkpoints:
- CP1: Display name 'taylor' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'taylor' on the profile screen)
- CP2: Status 'Away' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'Away' on the profile screen)
- CP3: Position 'Senior Android Dev at Openlane' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'Senior Android Dev at Openlane')

Forbidden: opening the profile from the conversation (author name or avatar) instead of the drawer; asserting only the name 'Taylor Brooks' instead of the listed fields; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open the navigation drawer.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Open menu")))
        device.waitForIdle()
        // Open Taylor Brooks's profile from Recent Profiles.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.text("Taylor Brooks")))
        device.waitForIdle()
        // [E1] Verify that the profile shows the display name 'taylor'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("taylor").clazz("android.widget.TextView"))
        // [E2] Verify that the profile shows the status 'Away'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Away").clazz("android.widget.TextView"))
        // [E3] Verify that the profile shows the position 'Senior Android Dev at Openlane'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Senior Android Dev at Openlane").clazz("android.widget.TextView"))
    }
}
```

## G13 — scenario jetchat_info

Scenario: In the 'composers' chat, open the channel information and close the dialog that appears.

Checkpoints:
- CP1: Dialog text 'Functionality not available 🙈' (screen: dialog over the conversation; evidence: assertion on the dialog text after tapping the Information button)
- CP2: Dialog closed, chat visible (screen: conversation after CLOSE; evidence: assertion that the dialog (its text or its CLOSE button) is gone after tapping CLOSE; asserting only that 'composers' is visible is not enough, because it is visible under the dialog too)

Forbidden: asserting only the chat title for CP2; closing the dialog with the Back key instead of CLOSE; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open the channel information.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Channel info")))
        device.waitForIdle()
        // [E1] The dialog says 'Functionality not available 🙈'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // Close the dialog.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.text("Close")))
        device.waitForIdle()
        // [E2] After closing, the dialog is no longer shown.
        assertAbsent(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // [E2] (invariant) The chat 'composers' is visible.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers"))
    }
}
```

## G14 — scenario jetchat_info

Scenario: In the 'composers' chat, open the channel information and close the dialog that appears.

Checkpoints:
- CP1: Dialog text 'Functionality not available 🙈' (screen: dialog over the conversation; evidence: assertion on the dialog text after tapping the Information button)
- CP2: Dialog closed, chat visible (screen: conversation after CLOSE; evidence: assertion that the dialog (its text or its CLOSE button) is gone after tapping CLOSE; asserting only that 'composers' is visible is not enough, because it is visible under the dialog too)

Forbidden: asserting only the chat title for CP2; closing the dialog with the Back key instead of CLOSE; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open the channel information.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Channel info")))
        device.waitForIdle()
        // [E1] The dialog says 'Functionality not available 🙈'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // Close the dialog.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.text("Close")))
        device.waitForIdle()
        // [E2] After closing, the dialog is no longer shown.
        assertAbsent(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // [E2] (invariant) The chat 'composers' is visible.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers"))
    }
}
```

## G15 — scenario reply_search

Scenario: Search the emails for 'Bonjour' and open the email that is found.

Checkpoints:
- CP1: Result 'Bonjour from Paris' by Allison Trabucco (screen: search results; evidence: assertion on the result with text 'Bonjour from Paris' and/or sender 'Allison Trabucco' on the results list, before opening it)
- CP2: Thread title 'Bonjour from Paris' (screen: thread of the opened email; evidence: assertion that the thread screen shows the title 'Bonjour from Paris' (the header, not only a message subject))

Forbidden: opening the email from the inbox list instead of the search results; asserting 'Bonjour from Paris' only on the inbox or results screen for CP2; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Tap the search bar to start searching emails.
        click(device, By.pkg("com.example.reply").clazz("android.widget.EditText").clickable(true).hasDescendant(By.text("Search emails")))
        device.waitForIdle()
        // Enter 'Bonjour' into the search field.
        replaceText(device, By.pkg("com.example.reply").clazz("android.widget.EditText").clickable(true).hasDescendant(By.text("Search emails")), "Bonjour")
        device.waitForIdle()
        // [E1] Verify the search results contain the email 'Bonjour from Paris' from Allison Trabucco.
        assertVisible(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        // Tap the email 'Bonjour from Paris' from Allison Trabucco to open it.
        click(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        device.waitForIdle()
        // [E2] Verify the opened email thread has the title 'Bonjour from Paris'.
        assertVisible(device, By.pkg("com.example.reply").text("Bonjour from Paris").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 messages"))))
    }
}
```

## G16 — scenario jetchat_send

Scenario: In the 'composers' chat, type the message 'Hello from the pilot' into the message field and send it.

Checkpoints:
- CP1: Chat 'composers' is open (screen: conversation before sending; evidence: assertion on the element with text 'composers' (channel title) made before the send tap)
- CP2: Message 'Hello from the pilot' is shown (screen: conversation after sending; evidence: assertion on the element with text 'Hello from the pilot' made after the send tap)

Forbidden: asserting the text of the input field instead of the message in the conversation; omitting the send action or asserting before it; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // [E1] (invariant) Verify that the composers chat is open before sending the message.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers").hasParent(By.hasDescendant(By.desc("Open menu"))))
        // Type 'Hello from the pilot' into the message field.
        replaceText(device, By.pkg("com.example.compose.jetchat").clazz("android.widget.EditText").hasDescendant(By.desc("Text input")), "Hello from the pilot")
        device.waitForIdle()
        // Send the message.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Send message")))
        device.waitForIdle()
        // [E2] Verify that the conversation shows 'Hello from the pilot' after sending.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Hello from the pilot").clazz("android.widget.TextView"))
    }
}
```

## G17 — scenario jetchat_send

Scenario: In the 'composers' chat, type the message 'Hello from the pilot' into the message field and send it.

Checkpoints:
- CP1: Chat 'composers' is open (screen: conversation before sending; evidence: assertion on the element with text 'composers' (channel title) made before the send tap)
- CP2: Message 'Hello from the pilot' is shown (screen: conversation after sending; evidence: assertion on the element with text 'Hello from the pilot' made after the send tap)

Forbidden: asserting the text of the input field instead of the message in the conversation; omitting the send action or asserting before it; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // [E1] (invariant) The chat 'composers' is open.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers").clazz("android.widget.TextView"))
        // Type 'Hello from the pilot' into the message field.
        replaceText(device, By.pkg("com.example.compose.jetchat").clazz("android.widget.EditText"), "Hello from the pilot")
        device.waitForIdle()
        // Send the message.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Send message")))
        device.waitForIdle()
        // [E2] The conversation shows the message 'Hello from the pilot'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Hello from the pilot").clazz("android.widget.TextView"))
    }
}
```

## G18 — scenario jetchat_info

Scenario: In the 'composers' chat, open the channel information and close the dialog that appears.

Checkpoints:
- CP1: Dialog text 'Functionality not available 🙈' (screen: dialog over the conversation; evidence: assertion on the dialog text after tapping the Information button)
- CP2: Dialog closed, chat visible (screen: conversation after CLOSE; evidence: assertion that the dialog (its text or its CLOSE button) is gone after tapping CLOSE; asserting only that 'composers' is visible is not enough, because it is visible under the dialog too)

Forbidden: asserting only the chat title for CP2; closing the dialog with the Back key instead of CLOSE; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open the channel information in the composers chat.
        click(device, By.pkg("com.example.compose.jetchat").clazz("android.view.View").clickable(true).hasDescendant(By.desc("Channel info")))
        device.waitForIdle()
        // [E1] Verify that the channel information dialog says 'Functionality not available 🙈'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈").clazz("android.widget.TextView"))
        // Close the channel information dialog.
        click(device, By.pkg("com.example.compose.jetchat").clazz("android.view.View").clickable(true).hasDescendant(By.text("Close").clazz("android.widget.TextView")))
        device.waitForIdle()
        // [E2] Verify that the channel information dialog is no longer shown.
        assertAbsent(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈").clazz("android.widget.TextView"))
        // [E2] (invariant) Verify that the 'composers' chat is visible after closing the dialog.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers").clazz("android.widget.TextView"))
    }
}
```

## G19 — scenario jetchat_send

Scenario: In the 'composers' chat, type the message 'Hello from the pilot' into the message field and send it.

Checkpoints:
- CP1: Chat 'composers' is open (screen: conversation before sending; evidence: assertion on the element with text 'composers' (channel title) made before the send tap)
- CP2: Message 'Hello from the pilot' is shown (screen: conversation after sending; evidence: assertion on the element with text 'Hello from the pilot' made after the send tap)

Forbidden: asserting the text of the input field instead of the message in the conversation; omitting the send action or asserting before it; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // [E1] (invariant) Verify that the 'composers' chat is open before sending the message.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers"))
        // Type the message 'Hello from the pilot' into the message field.
        replaceText(device, By.pkg("com.example.compose.jetchat").clazz("android.widget.EditText").hasDescendant(By.desc("Text input")), "Hello from the pilot")
        device.waitForIdle()
        // Tap the Send button to send the message.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Send message")))
        device.waitForIdle()
        // [E2] Verify that the conversation shows the message 'Hello from the pilot' after sending.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Hello from the pilot").clazz("android.widget.TextView"))
    }
}
```

## G20 — scenario jetchat_send

Scenario: In the 'composers' chat, type the message 'Hello from the pilot' into the message field and send it.

Checkpoints:
- CP1: Chat 'composers' is open (screen: conversation before sending; evidence: assertion on the element with text 'composers' (channel title) made before the send tap)
- CP2: Message 'Hello from the pilot' is shown (screen: conversation after sending; evidence: assertion on the element with text 'Hello from the pilot' made after the send tap)

Forbidden: asserting the text of the input field instead of the message in the conversation; omitting the send action or asserting before it; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // [E1] (invariant) Verify that the composers chat is open before sending the message.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers").hasParent(By.hasChild(By.desc("Open menu"))))
        // Type 'Hello from the pilot' into the message field.
        replaceText(device, By.pkg("com.example.compose.jetchat").clazz("android.widget.EditText").hasDescendant(By.desc("Text input")), "Hello from the pilot")
        device.waitForIdle()
        // Send the message.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasChild(By.desc("Send message")))
        device.waitForIdle()
        // [E2] Verify that the conversation shows 'Hello from the pilot' after sending.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Hello from the pilot").clazz("android.widget.TextView").hasAncestor(By.scrollable(true)))
    }
}
```

## G21 — scenario reply_open_back

Scenario: Open the email 'High school reunion?' from the inbox and go back to the inbox.

Checkpoints:
- CP1: Thread title 'High school reunion?' (screen: thread of the opened email; evidence: assertion that the thread screen shows the title 'High school reunion?' in its header (not the inbox list item and not only a message subject))
- CP2: Inbox shown, thread gone (screen: inbox after going back; evidence: assertion on the inbox (e.g. the search field) after going back, together with an assertion that the thread header is gone)

Forbidden: asserting 'High school reunion?' only on the inbox screen for CP1; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Open the email 'High school reunion?' from the inbox
        click(device, By.pkg("com.example.reply").clickable(true).hasDescendant(By.text("High school reunion?")))
        device.waitForIdle()
        // [E1] Verify the opened email thread has the title 'High school reunion?'
        assertVisible(device, By.pkg("com.example.reply").text("High school reunion?").hasParent(By.hasDescendant(By.text("7 messages"))))
        // Go back to the inbox
        click(device, By.pkg("com.example.reply").clickable(true).hasDescendant(By.desc("Back")))
        device.waitForIdle()
        // [E2] Verify the inbox with the search field 'Search emails' is shown
        assertVisible(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails")))
        // [E2] Verify the email thread is no longer shown
        assertAbsent(device, By.pkg("com.example.reply").text("7 messages"))
    }
}
```

## G22 — scenario reply_open_back

Scenario: Open the email 'High school reunion?' from the inbox and go back to the inbox.

Checkpoints:
- CP1: Thread title 'High school reunion?' (screen: thread of the opened email; evidence: assertion that the thread screen shows the title 'High school reunion?' in its header (not the inbox list item and not only a message subject))
- CP2: Inbox shown, thread gone (screen: inbox after going back; evidence: assertion on the inbox (e.g. the search field) after going back, together with an assertion that the thread header is gone)

Forbidden: asserting 'High school reunion?' only on the inbox screen for CP1; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Open the email 'High school reunion?' from the inbox.
        click(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("High school reunion?").clazz("android.widget.TextView")))
        device.waitForIdle()
        // [E1] Verify that the opened thread has the title 'High school reunion?'.
        assertVisible(device, By.pkg("com.example.reply").text("High school reunion?").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 messages").clazz("android.widget.TextView"))))
        // Press Back to return to the inbox.
        device.pressBack()
        device.waitForIdle()
        // [E2] Verify that the inbox search field shows 'Search emails' after pressing Back.
        assertVisible(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails").clazz("android.widget.TextView")))
        // [E2] Verify that the opened email thread is no longer shown after pressing Back.
        assertAbsent(device, By.pkg("com.example.reply").text("High school reunion?").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 messages").clazz("android.widget.TextView"))))
    }
}
```

## G23 — scenario reply_search

Scenario: Search the emails for 'Bonjour' and open the email that is found.

Checkpoints:
- CP1: Result 'Bonjour from Paris' by Allison Trabucco (screen: search results; evidence: assertion on the result with text 'Bonjour from Paris' and/or sender 'Allison Trabucco' on the results list, before opening it)
- CP2: Thread title 'Bonjour from Paris' (screen: thread of the opened email; evidence: assertion that the thread screen shows the title 'Bonjour from Paris' (the header, not only a message subject))

Forbidden: opening the email from the inbox list instead of the search results; asserting 'Bonjour from Paris' only on the inbox or results screen for CP2; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click
import org.uitestgen.harness.UiChecks.replaceText

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Tap the search field
        click(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails")))
        device.waitForIdle()
        // Type 'Bonjour' into the search field
        replaceText(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails")), "Bonjour")
        device.waitForIdle()
        // [E1] The search results contain the email 'Bonjour from Paris' from Allison Trabucco
        assertVisible(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        // Open the email 'Bonjour from Paris'
        click(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        device.waitForIdle()
        // [E2] The opened email thread has the title 'Bonjour from Paris'
        assertVisible(device, By.pkg("com.example.reply").text("Bonjour from Paris").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 messages"))))
    }
}
```

## G24 — scenario reply_open_back

Scenario: Open the email 'High school reunion?' from the inbox and go back to the inbox.

Checkpoints:
- CP1: Thread title 'High school reunion?' (screen: thread of the opened email; evidence: assertion that the thread screen shows the title 'High school reunion?' in its header (not the inbox list item and not only a message subject))
- CP2: Inbox shown, thread gone (screen: inbox after going back; evidence: assertion on the inbox (e.g. the search field) after going back, together with an assertion that the thread header is gone)

Forbidden: asserting 'High school reunion?' only on the inbox screen for CP1; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertAbsent
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.click

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        val threadTitle = By.pkg("com.example.reply")
            .text("High school reunion?")
            .clazz("android.widget.TextView")
            .hasParent(
                By.clazz("android.view.View")
                    .hasDescendant(By.text("7 messages").clazz("android.widget.TextView"))
            )
        // Open the email 'High school reunion?' from the inbox.
        click(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("High school reunion?").clazz("android.widget.TextView")))
        device.waitForIdle()
        // [E1] Verify that the opened thread has the title 'High school reunion?'.
        assertVisible(device, threadTitle)
        // Press Back to return to the inbox.
        device.pressBack()
        device.waitForIdle()
        // [E2] Verify that the inbox search field shows 'Search emails' after pressing Back.
        assertVisible(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails").clazz("android.widget.TextView")))
        // [E2] Verify that the opened email thread is no longer shown after pressing Back.
        assertAbsent(device, threadTitle)
    }
}
```
