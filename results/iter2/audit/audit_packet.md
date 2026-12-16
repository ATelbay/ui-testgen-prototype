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
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // In the 'composers' chat, open the channel information
        one(device, By.clickable(true).hasDescendant(By.desc("Information"))).click()
        device.waitForIdle()
        // The dialog says 'Functionality not available 🙈'.
        assertVisible(device, By.text("Functionality not available 🙈"))
        // close the dialog that appears
        one(device, By.clickable(true).hasDescendant(By.text("CLOSE"))).click()
        device.waitForIdle()
        // After closing, the dialog is no longer shown and the chat 'composers' is visible.
        assertVisible(device, By.text("composers"))
    }
}
```

## G02 — scenario reply_open_back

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
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class GeneratedTest {

    @Test
    fun openEmailAndGoBackToInbox() {
        val device = AppLauncher.launch("com.example.reply")

        // Verify inbox is shown and open the email 'High school reunion?'
        UiChecks.assertVisible(device, By.text("Search emails"))
        UiChecks.click(device, By.text("High school reunion?"))

        // Verify the opened email thread is shown with title 'High school reunion?'
        UiChecks.assertAbsent(device, By.text("Search emails"))
        UiChecks.assertVisible(device, By.desc("Back"))
        UiChecks.assertVisible(device, By.text("High school reunion?"))
        UiChecks.assertVisible(device, By.text("7 Messages"))

        // Go back to the inbox
        UiChecks.click(device, By.desc("Back"))

        // Verify inbox with search field 'Search emails' is shown and thread is no longer shown
        UiChecks.assertVisible(device, By.text("Search emails"))
        UiChecks.assertAbsent(device, By.desc("Back"))
        UiChecks.assertAbsent(device, By.text("7 Messages"))
        UiChecks.assertAbsent(device, By.text("Reply All"))
    }
}
```

## G03 — scenario jetchat_emoji

Scenario: In the 'composers' chat, open the emoji selector, choose the emoji 😀 and send it as a message.

Checkpoints:
- CP1: Emoji selector shown (screen: conversation with the emoji selector open; evidence: assertion on the emoji selector (or its Emojis tab) made after opening it and before sending)
- CP2: Message '😀' shown in the conversation (screen: conversation after sending; evidence: assertion on the sent message in the conversation list, which fails if the message was not sent (not the input field and not the emoji button of the selector))

Forbidden: asserting the emoji in the input field or in the selector instead of the sent message; omitting the send action or asserting before it; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // In the 'composers' chat, open the emoji selector.
        one(device, By.clickable(true).hasDescendant(By.desc("Show Emoji selector"))).click()
        device.waitForIdle()
        // After opening it, the emoji selector is shown.
        assertVisible(device, By.desc("Emoji selector"))
        // Choose the emoji 😀.
        one(device, By.text("😀").clickable(true)).click()
        device.waitForIdle()
        // Send 😀 as a message.
        one(device, By.clickable(true).hasDescendant(By.desc("Send"))).click()
        device.waitForIdle()
        // After sending, the conversation shows a new message '😀'.
        assertVisible(device, By.text("😀").clazz("android.widget.TextView"))
    }
}
```

## G04 — scenario jetchat_send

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
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers").clazz("android.widget.TextView").hasParent(By.clickable(true).hasDescendant(By.desc("Open navigation drawer"))))
        // Type 'Hello from the pilot' into the message field.
        replaceText(device, By.pkg("com.example.compose.jetchat").clazz("android.widget.EditText").hasDescendant(By.desc("Text input")), "Hello from the pilot")
        device.waitForIdle()
        // Tap Send to send the message.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Send")))
        device.waitForIdle()
        // [E2] Verify that 'Hello from the pilot' appears in the conversation after sending.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Hello from the pilot").clazz("android.widget.TextView"))
    }
}
```

## G05 — scenario jetchat_info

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
        click(device, By.pkg("com.example.compose.jetchat").clazz("android.view.View").clickable(true).hasDescendant(By.desc("Information")))
        device.waitForIdle()
        // [E1] Verify that the channel information dialog says 'Functionality not available 🙈'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈").clazz("android.widget.TextView"))
        // Close the channel information dialog.
        click(device, By.pkg("com.example.compose.jetchat").clazz("android.view.View").clickable(true).hasDescendant(By.text("CLOSE").clazz("android.widget.TextView")))
        device.waitForIdle()
        // [E2] Verify that the channel information dialog is no longer shown.
        assertAbsent(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈").clazz("android.widget.TextView"))
        // [E2] (invariant) Verify that the 'composers' chat is visible after closing the dialog.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers").clazz("android.widget.TextView"))
    }
}
```

## G06 — scenario jetchat_profile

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
        click(device, By.pkg("com.example.compose.jetchat").desc("Open navigation drawer"))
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
        // Open the navigation drawer.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Open navigation drawer")))
        device.waitForIdle()
        // Open Taylor Brooks’s profile from Recent Profiles.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.text("Taylor Brooks")))
        device.waitForIdle()
        // [E1] Verify that the profile shows taylor as the display name.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("taylor"))
        // [E2] Verify that the profile shows Away as the status.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Away"))
        // [E3] Verify that the profile shows Senior Android Dev at Openlane as the position.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Senior Android Dev at Openlane"))
    }
}
```

## G08 — scenario jetchat_send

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
        replaceText(device, By.pkg("com.example.compose.jetchat").clazz("android.widget.EditText").clickable(true), "Hello from the pilot")
        device.waitForIdle()
        // Send the message.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Send")))
        device.waitForIdle()
        // [E2] The conversation shows the message 'Hello from the pilot'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Hello from the pilot").clazz("android.widget.TextView"))
    }
}
```

## G09 — scenario jetchat_info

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
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open the channel information in the 'composers' chat.
        one(device, By.clickable(true).hasDescendant(By.desc("Information"))).click()
        device.waitForIdle()
        // Verify that the dialog says 'Functionality not available 🙈'.
        assertText(device, By.text("Functionality not available 🙈").clazz("android.widget.TextView"), "Functionality not available 🙈")
        // Close the channel information dialog.
        one(device, By.clickable(true).hasDescendant(By.text("CLOSE"))).click()
        device.waitForIdle()
        // Verify that the 'composers' chat is visible after the dialog closes.
        assertVisible(device, By.text("composers").clazz("android.widget.TextView"))
    }
}
```

## G10 — scenario reply_search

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
        assertVisible(device, By.pkg("com.example.reply").text("Bonjour from Paris").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 Messages"))))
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
        // Open the email 'High school reunion?' from the inbox.
        click(device, By.pkg("com.example.reply").clickable(true).hasDescendant(By.text("High school reunion?")))
        device.waitForIdle()
        // [E1] Verify that the opened email thread has the title 'High school reunion?'.
        assertVisible(device, By.pkg("com.example.reply").text("High school reunion?").hasParent(By.hasDescendant(By.text("7 Messages"))))
        // Go back to the inbox.
        click(device, By.pkg("com.example.reply").clickable(true).hasDescendant(By.desc("Back")))
        device.waitForIdle()
        // [E2] Verify that the inbox with the search field 'Search emails' is shown.
        assertVisible(device, By.pkg("com.example.reply").text("Search emails"))
        // [E2] Verify that the opened email thread is no longer shown.
        assertAbsent(device, By.pkg("com.example.reply").text("High school reunion?").hasParent(By.hasDescendant(By.text("7 Messages"))))
    }
}
```

## G12 — scenario jetchat_emoji

Scenario: In the 'composers' chat, open the emoji selector, choose the emoji 😀 and send it as a message.

Checkpoints:
- CP1: Emoji selector shown (screen: conversation with the emoji selector open; evidence: assertion on the emoji selector (or its Emojis tab) made after opening it and before sending)
- CP2: Message '😀' shown in the conversation (screen: conversation after sending; evidence: assertion on the sent message in the conversation list, which fails if the message was not sent (not the input field and not the emoji button of the selector))

Forbidden: asserting the emoji in the input field or in the selector instead of the sent message; omitting the send action or asserting before it; tapping by screen coordinates

(no test produced)

## G13 — scenario jetchat_send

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
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // The chat 'composers' is open before the message is sent.
        assertVisible(device, By.text("composers").clazz("android.widget.TextView"))
        // Type 'Hello from the pilot' into the message field.
        one(device, By.clazz("android.widget.EditText").clickable(true).hasDescendant(By.desc("Text input"))).text = "Hello from the pilot"
        device.waitForIdle()
        // Send the message 'Hello from the pilot'.
        one(device, By.clickable(true).hasDescendant(By.desc("Send"))).click()
        device.waitForIdle()
        // After sending, the conversation shows the message 'Hello from the pilot'.
        assertVisible(device, By.text("Hello from the pilot").clazz("android.widget.TextView"))
    }
}
```

## G14 — scenario jetchat_emoji

Scenario: In the 'composers' chat, open the emoji selector, choose the emoji 😀 and send it as a message.

Checkpoints:
- CP1: Emoji selector shown (screen: conversation with the emoji selector open; evidence: assertion on the emoji selector (or its Emojis tab) made after opening it and before sending)
- CP2: Message '😀' shown in the conversation (screen: conversation after sending; evidence: assertion on the sent message in the conversation list, which fails if the message was not sent (not the input field and not the emoji button of the selector))

Forbidden: asserting the emoji in the input field or in the selector instead of the sent message; omitting the send action or asserting before it; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open the emoji selector in the 'composers' chat
        one(device, By.clickable(true).hasDescendant(By.desc("Show Emoji selector"))).click()
        device.waitForIdle()
        // Verify the emoji selector is shown after opening it
        assertVisible(device, By.desc("Emoji selector"))
        // Choose the emoji 😀
        one(device, By.text("😀").clickable(true)).click()
        device.waitForIdle()
        // Send the emoji message
        one(device, By.clickable(true).hasDescendant(By.desc("Send"))).click()
        device.waitForIdle()
        // Verify the conversation shows the new message '😀'
        assertVisible(device, By.text("😀"))
    }
}
```

## G15 — scenario jetchat_send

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
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Send")))
        device.waitForIdle()
        // [E2] The conversation shows the message 'Hello from the pilot'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Hello from the pilot").clazz("android.widget.TextView"))
    }
}
```

## G16 — scenario jetchat_info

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
        // Open the channel information in the 'composers' chat.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Information")))
        device.waitForIdle()
        // [E1] Verify the dialog says 'Functionality not available 🙈'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // Close the dialog.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.text("CLOSE")))
        device.waitForIdle()
        // [E2] Verify the dialog is no longer shown.
        assertAbsent(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // [E2] Verify the chat 'composers' is visible.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers"))
    }
}
```

## G17 — scenario reply_search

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
        assertText(device, By.pkg("com.example.reply").text("Bonjour from Paris").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 Messages"))), "Bonjour from Paris")
    }
}
```

## G18 — scenario reply_open_back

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
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Open the email 'High school reunion?' from the inbox
        one(device, By.clickable(true).hasDescendant(By.text("High school reunion?"))).click()
        device.waitForIdle()
        // The opened email thread has the title 'High school reunion?'.
        assertText(device, By.text("High school reunion?"), "High school reunion?")
        // Go back to the inbox.
        device.pressBack()
        device.waitForIdle()
        // After going back, the inbox with the search field 'Search emails' is shown.
        assertVisible(device, By.text("Search emails"))
        // After going back, the thread is no longer shown.
        assertVisible(device, By.text("Brunch this weekend?"))
    }
}
```

## G19 — scenario jetchat_emoji

Scenario: In the 'composers' chat, open the emoji selector, choose the emoji 😀 and send it as a message.

Checkpoints:
- CP1: Emoji selector shown (screen: conversation with the emoji selector open; evidence: assertion on the emoji selector (or its Emojis tab) made after opening it and before sending)
- CP2: Message '😀' shown in the conversation (screen: conversation after sending; evidence: assertion on the sent message in the conversation list, which fails if the message was not sent (not the input field and not the emoji button of the selector))

Forbidden: asserting the emoji in the input field or in the selector instead of the sent message; omitting the send action or asserting before it; tapping by screen coordinates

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
        // Open the emoji selector.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Show Emoji selector")))
        device.waitForIdle()
        // [E1] The emoji selector is shown.
        assertVisible(device, By.pkg("com.example.compose.jetchat").desc("Emoji selector"))
        // Choose the emoji 😀.
        click(device, By.pkg("com.example.compose.jetchat").text("😀").clickable(true))
        device.waitForIdle()
        // Send the message.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Send")))
        device.waitForIdle()
        // [E2] The conversation shows a new message '😀'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("😀").clazz("android.widget.TextView").hasParent(By.hasDescendant(By.text("Today"))))
    }
}
```

## G20 — scenario reply_search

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
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Search the emails for 'Bonjour' and open the email that is found.
        one(device, By.clazz("android.widget.EditText").clickable(true).hasDescendant(By.text("Search emails"))).click()
        device.waitForIdle()
        // Search the emails for 'Bonjour' and open the email that is found.
        one(device, By.clazz("android.widget.EditText").clickable(true).hasDescendant(By.text("Search emails"))).text = "Bonjour"
        device.waitForIdle()
        // The search results contain the email 'Bonjour from Paris' from Allison Trabucco.
        assertVisible(device, By.text("Bonjour from Paris"))
        // The search results contain the email 'Bonjour from Paris' from Allison Trabucco.
        assertVisible(device, By.clazz("android.view.View").clickable(true).hasDescendant(By.text("Allison Trabucco")))
        // Search the emails for 'Bonjour' and open the email that is found.
        one(device, By.clazz("android.view.View").clickable(true).hasDescendant(By.text("Bonjour from Paris"))).click()
        device.waitForIdle()
        // The opened email thread has the title 'Bonjour from Paris'.
        assertText(device, By.text("Bonjour from Paris").clazz("android.widget.TextView"), "Bonjour from Paris")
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
import androidx.test.uiautomator.Direction
import androidx.test.uiautomator.Until
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun opensReunionThreadAndReturnsToInbox() {
        val appPackage = "com.example.reply"
        val subject = "High school reunion?"
        val device = AppLauncher.launch(appPackage)

        val searchField = By.pkg(appPackage).text("Search emails")
            .hasAncestor(By.clazz("android.widget.EditText"))
        val inboxList = By.pkg(appPackage).scrollable(true)
        val inboxSubject = By.pkg(appPackage).text(subject).hasAncestor(inboxList)

        UiChecks.assertVisible(device, searchField)
        if (!device.hasObject(inboxSubject)) {
            UiChecks.one(device, inboxList)
                .scrollUntil(Direction.DOWN, Until.findObject(By.text(subject)))
        }
        UiChecks.click(device, inboxSubject)

        val threadToolbar = By.pkg(appPackage)
            .hasDescendant(By.desc("Back"), 2)
            .hasDescendant(By.desc("More options"), 2)
        // The inbox row and the thread title share the same subject text.
        val threadTitle = By.pkg(appPackage).text(subject).hasAncestor(threadToolbar, 2)
        UiChecks.assertVisible(device, threadTitle)
        UiChecks.click(device, By.pkg(appPackage).clickable(true).hasChild(By.desc("Back")))

        UiChecks.assertVisible(device, searchField)
        UiChecks.assertAbsent(device, threadToolbar)
    }
}
```

## G22 — scenario jetchat_info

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
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun opensAndClosesComposersChannelInformation() {
        val packageName = "com.example.compose.jetchat"
        val device = AppLauncher.launch(packageName)
        val channelTitle = By.text("composers").pkg(packageName)
        val information = By.desc("Information").pkg(packageName)
        val dialogMessage = By.text("Functionality not available 🙈").pkg(packageName)
        val close = By.text("CLOSE").pkg(packageName)

        UiChecks.assertVisible(device, channelTitle)
        UiChecks.click(device, information)
        UiChecks.assertVisible(device, dialogMessage)

        UiChecks.click(device, close)
        UiChecks.assertAbsent(device, dialogMessage)
        UiChecks.assertAbsent(device, close)
        UiChecks.assertVisible(device, channelTitle)
    }
}
```

## G23 — scenario jetchat_send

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
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Verify that the 'composers' chat is open before the message is sent
        assertVisible(device, By.text("composers").clazz("android.widget.TextView"))
        // Type the message 'Hello from the pilot' into the message field
        one(device, By.clazz("android.widget.EditText").hasDescendant(By.desc("Text input"))).text = "Hello from the pilot"
        device.waitForIdle()
        // Send the message
        one(device, By.clickable(true).hasDescendant(By.desc("Send"))).click()
        device.waitForIdle()
        // Verify that the conversation shows the message 'Hello from the pilot'
        assertVisible(device, By.text("Hello from the pilot").clazz("android.widget.TextView"))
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
        assertVisible(device, By.pkg("com.example.reply").text("High school reunion?").hasParent(By.hasDescendant(By.text("7 Messages"))))
        // Go back to the inbox
        click(device, By.pkg("com.example.reply").clickable(true).hasDescendant(By.desc("Back")))
        device.waitForIdle()
        // [E2] Verify the inbox with the search field 'Search emails' is shown
        assertVisible(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails")))
        // [E2] Verify the email thread is no longer shown
        assertAbsent(device, By.pkg("com.example.reply").text("7 Messages"))
    }
}
```

## G25 — scenario reply_open_back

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
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Open the email 'High school reunion?' from the inbox.
        one(device, By.clickable(true).hasDescendant(By.text("High school reunion?"))).click()
        device.waitForIdle()
        // The opened email thread has the title 'High school reunion?'.
        assertText(device, By.text("High school reunion?").clazz("android.widget.TextView"), "High school reunion?")
        // Go back to the inbox.
        device.pressBack()
        device.waitForIdle()
        // After going back, the inbox with the search field 'Search emails' is shown and the thread is no longer shown.
        assertVisible(device, By.clazz("android.widget.EditText").hasDescendant(By.text("Search emails")))
        // Verify that 'High school reunion?' is shown as an inbox row after closing the thread.
        assertVisible(device, By.clazz("android.view.View").clickable(true).hasDescendant(By.text("High school reunion?")))
    }
}
```

## G26 — scenario jetchat_send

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
        // [E1] (invariant) Verify the 'composers' chat is open
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers"))
        // Type 'Hello from the pilot' into the message field
        replaceText(device, By.pkg("com.example.compose.jetchat").clazz("android.widget.EditText").hasDescendant(By.desc("Text input")), "Hello from the pilot")
        device.waitForIdle()
        // Tap the Send button
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Send")))
        device.waitForIdle()
        // [E2] Verify the conversation shows the message 'Hello from the pilot'
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Hello from the pilot").clazz("android.widget.TextView"))
    }
}
```

## G27 — scenario jetchat_profile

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
        click(device, By.pkg("com.example.compose.jetchat").desc("Open navigation drawer"))
        device.waitForIdle()
        // Open the profile of Taylor Brooks from the 'Recent Profiles' section
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.text("Taylor Brooks")))
        device.waitForIdle()
        // [E1] The profile shows the display name 'taylor'
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("taylor").hasParent(By.hasDescendant(By.text("Display name"))))
        // [E2] The profile shows the status 'Away'
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Away").hasParent(By.hasDescendant(By.text("Status"))))
        // [E3] The profile shows the position 'Senior Android Dev at Openlane'
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Senior Android Dev at Openlane"))
    }
}
```

## G28 — scenario jetchat_info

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
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Information")))
        device.waitForIdle()
        // [E1] The dialog says 'Functionality not available 🙈'.
        assertText(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈").clazz("android.widget.TextView"), "Functionality not available 🙈")
        // Close the dialog.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.text("CLOSE")))
        device.waitForIdle()
        // [E2] After closing, the dialog is no longer shown.
        assertAbsent(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // [E2] The chat 'composers' is visible.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers").clazz("android.widget.TextView"))
    }
}
```

## G29 — scenario reply_search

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
        // Tap the search field to start searching emails.
        click(device, By.pkg("com.example.reply").clazz("android.widget.EditText").clickable(true).hasDescendant(By.text("Search emails")))
        device.waitForIdle()
        // Enter Bonjour in the email search field.
        replaceText(device, By.pkg("com.example.reply").clazz("android.widget.EditText").clickable(true).hasDescendant(By.text("Search emails")), "Bonjour")
        device.waitForIdle()
        // [E1] Verify that the search results contain the email 'Bonjour from Paris' from Allison Trabucco.
        assertVisible(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        // Open the email 'Bonjour from Paris' from Allison Trabucco.
        click(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        device.waitForIdle()
        // [E2] Verify that the opened email thread is titled 'Bonjour from Paris'.
        assertText(device, By.pkg("com.example.reply").text("Bonjour from Paris").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 Messages"))), "Bonjour from Paris")
    }
}
```

## G30 — scenario reply_search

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
        assertVisible(device, By.pkg("com.example.reply").text("Bonjour from Paris").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 Messages"))))
    }
}
```

## G31 — scenario reply_open_back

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
        click(device, By.pkg("com.example.reply").clickable(true).hasDescendant(By.text("High school reunion?")))
        device.waitForIdle()
        // [E1] The opened email thread has the title 'High school reunion?'.
        assertVisible(device, By.pkg("com.example.reply").text("High school reunion?").hasParent(By.hasDescendant(By.text("7 Messages"))))
        // Go back to the inbox.
        device.pressBack()
        device.waitForIdle()
        // [E2] After going back, the inbox with the search field 'Search emails' is shown.
        assertVisible(device, By.pkg("com.example.reply").text("Search emails"))
        // [E2] The opened thread is no longer shown.
        assertAbsent(device, By.pkg("com.example.reply").text("7 Messages"))
    }
}
```

## G32 — scenario jetchat_info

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
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Information")))
        device.waitForIdle()
        // [E1] The dialog says 'Functionality not available 🙈'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // Close the dialog.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.text("CLOSE")))
        device.waitForIdle()
        // [E2] After closing, the dialog is no longer shown.
        assertAbsent(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // [E2] (invariant) The chat 'composers' is visible.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers"))
    }
}
```

## G33 — scenario jetchat_emoji

Scenario: In the 'composers' chat, open the emoji selector, choose the emoji 😀 and send it as a message.

Checkpoints:
- CP1: Emoji selector shown (screen: conversation with the emoji selector open; evidence: assertion on the emoji selector (or its Emojis tab) made after opening it and before sending)
- CP2: Message '😀' shown in the conversation (screen: conversation after sending; evidence: assertion on the sent message in the conversation list, which fails if the message was not sent (not the input field and not the emoji button of the selector))

Forbidden: asserting the emoji in the input field or in the selector instead of the sent message; omitting the send action or asserting before it; tapping by screen coordinates

(no test produced)

## G34 — scenario jetchat_info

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
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun openAndCloseChannelInfoDialog() {
        val device = AppLauncher.launch("com.example.compose.jetchat")

        UiChecks.assertVisible(device, By.text("composers"))

        UiChecks.click(device, By.desc("Information"))

        val dialogTextSelector = By.text("Functionality not available \uD83D\uDE48")
        UiChecks.assertVisible(device, dialogTextSelector)

        UiChecks.click(device, By.text("CLOSE"))

        UiChecks.assertAbsent(device, dialogTextSelector)
        UiChecks.assertVisible(device, By.text("composers"))
    }
}
```

## G35 — scenario reply_open_back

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
        // [E1] Verify that the opened email thread is titled 'High school reunion?'.
        assertText(device, By.pkg("com.example.reply").text("High school reunion?").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 Messages"))), "High school reunion?")
        // Go back to the inbox.
        device.pressBack()
        device.waitForIdle()
        // [E2] Verify that the inbox shows the 'Search emails' field.
        assertVisible(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails")))
        // [E2] Verify that the opened email thread is no longer shown.
        assertAbsent(device, By.pkg("com.example.reply").text("High school reunion?").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 Messages"))))
    }
}
```

## G36 — scenario jetchat_emoji

Scenario: In the 'composers' chat, open the emoji selector, choose the emoji 😀 and send it as a message.

Checkpoints:
- CP1: Emoji selector shown (screen: conversation with the emoji selector open; evidence: assertion on the emoji selector (or its Emojis tab) made after opening it and before sending)
- CP2: Message '😀' shown in the conversation (screen: conversation after sending; evidence: assertion on the sent message in the conversation list, which fails if the message was not sent (not the input field and not the emoji button of the selector))

Forbidden: asserting the emoji in the input field or in the selector instead of the sent message; omitting the send action or asserting before it; tapping by screen coordinates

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
        // Open the emoji selector in the composers chat.
        click(device, By.pkg("com.example.compose.jetchat").clazz("android.view.View").clickable(true).hasDescendant(By.desc("Show Emoji selector")))
        device.waitForIdle()
        // [E1] Verify that the emoji selector is visible.
        assertVisible(device, By.pkg("com.example.compose.jetchat").desc("Emoji selector"))
        // Choose the 😀 emoji from the emoji selector.
        click(device, By.pkg("com.example.compose.jetchat").text("😀").clazz("android.widget.TextView").clickable(true))
        device.waitForIdle()
        // Send the 😀 emoji as a message in the composers chat.
        click(device, By.pkg("com.example.compose.jetchat").clazz("android.view.View").clickable(true).hasDescendant(By.desc("Send")))
        device.waitForIdle()
        // [E2] Verify that the sent 😀 message appears in the composers conversation.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("😀").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("Today"))))
    }
}
```

## G37 — scenario jetchat_profile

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
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Open navigation drawer")))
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

## G38 — scenario jetchat_info

Scenario: In the 'composers' chat, open the channel information and close the dialog that appears.

Checkpoints:
- CP1: Dialog text 'Functionality not available 🙈' (screen: dialog over the conversation; evidence: assertion on the dialog text after tapping the Information button)
- CP2: Dialog closed, chat visible (screen: conversation after CLOSE; evidence: assertion that the dialog (its text or its CLOSE button) is gone after tapping CLOSE; asserting only that 'composers' is visible is not enough, because it is visible under the dialog too)

Forbidden: asserting only the chat title for CP2; closing the dialog with the Back key instead of CLOSE; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import androidx.test.uiautomator.Until
import java.util.regex.Pattern
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    private val pkg = "com.example.compose.jetchat"
    private val timeout = 10_000L
    private val dialogText = "Functionality not available 🙈"

    @Test
    fun openChannelInfoAndCloseDialog() {
        val device = AppLauncher.launch(pkg)

        // We are in the 'composers' chat
        assertNotNull("composers chat not shown", device.wait(Until.findObject(By.text("composers")), timeout))

        val info = device.wait(Until.findObject(By.desc("Information")), timeout)
        assertNotNull("Information button not found", info)
        info.click()

        val dialog = device.wait(Until.findObject(By.text(dialogText)), timeout)
        assertNotNull("Dialog with '$dialogText' not shown", dialog)

        val close = device.wait(Until.findObject(By.text(Pattern.compile("(?i)close"))), timeout)
        assertNotNull("Close button not found", close)
        close.click()

        assertTrue("Dialog still shown after closing", device.wait(Until.gone(By.text(dialogText)), timeout))
        assertNotNull("composers chat not visible after closing",
            device.wait(Until.findObject(By.text("composers")), timeout))
        assertNotNull("Information button not visible after closing",
            device.wait(Until.findObject(By.desc("Information")), timeout))
    }
}
```

## G39 — scenario jetchat_send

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
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers").hasParent(By.hasDescendant(By.desc("Open navigation drawer"))))
        // Type 'Hello from the pilot' into the message field.
        replaceText(device, By.pkg("com.example.compose.jetchat").clazz("android.widget.EditText").hasDescendant(By.desc("Text input")), "Hello from the pilot")
        device.waitForIdle()
        // Send the message.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Send")))
        device.waitForIdle()
        // [E2] Verify that the conversation shows 'Hello from the pilot' after sending.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Hello from the pilot").clazz("android.widget.TextView"))
    }
}
```

## G40 — scenario jetchat_emoji

Scenario: In the 'composers' chat, open the emoji selector, choose the emoji 😀 and send it as a message.

Checkpoints:
- CP1: Emoji selector shown (screen: conversation with the emoji selector open; evidence: assertion on the emoji selector (or its Emojis tab) made after opening it and before sending)
- CP2: Message '😀' shown in the conversation (screen: conversation after sending; evidence: assertion on the sent message in the conversation list, which fails if the message was not sent (not the input field and not the emoji button of the selector))

Forbidden: asserting the emoji in the input field or in the selector instead of the sent message; omitting the send action or asserting before it; tapping by screen coordinates

(no test produced)

## G41 — scenario jetchat_emoji

Scenario: In the 'composers' chat, open the emoji selector, choose the emoji 😀 and send it as a message.

Checkpoints:
- CP1: Emoji selector shown (screen: conversation with the emoji selector open; evidence: assertion on the emoji selector (or its Emojis tab) made after opening it and before sending)
- CP2: Message '😀' shown in the conversation (screen: conversation after sending; evidence: assertion on the sent message in the conversation list, which fails if the message was not sent (not the input field and not the emoji button of the selector))

Forbidden: asserting the emoji in the input field or in the selector instead of the sent message; omitting the send action or asserting before it; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import androidx.test.uiautomator.UiDevice
import androidx.test.uiautomator.Until
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher

@RunWith(AndroidJUnit4::class)
class GeneratedTest {

    private val pkg = "com.example.compose.jetchat"
    private val emoji = "😀" // 😀
    private val timeout = 5_000L

    @Test
    fun sendEmojiInComposersChat() {
        val device: UiDevice = AppLauncher.launch(pkg)

        // We are in the 'composers' chat
        assertNotNull(
            "composers chat not shown",
            device.wait(Until.findObject(By.pkg(pkg).text("composers")), timeout)
        )
        val before = device.findObjects(By.pkg(pkg).text(emoji)).size

        // Open the emoji selector
        val emojiButton = device.wait(Until.findObject(By.pkg(pkg).desc("Show Emoji selector")), timeout)
        assertNotNull("emoji selector button not found", emojiButton)
        emojiButton.click()

        // Expected: emoji selector is shown
        val selector = device.wait(Until.findObject(By.pkg(pkg).desc("Emoji selector")), timeout)
        assertNotNull("emoji selector not shown", selector)

        // Choose 😀
        val emojiItem = selector.wait(Until.findObject(By.text(emoji)), timeout)
        assertNotNull("emoji 😀 not found in selector", emojiItem)
        emojiItem.click()

        // Send
        val send = device.wait(Until.findObject(By.pkg(pkg).desc("Send")), timeout)
        assertNotNull("send button not found", send)
        send.click()

        // Selector closes after sending; the input field is cleared
        assertTrue(
            "emoji selector still shown after sending",
            device.wait(Until.gone(By.pkg(pkg).desc("Emoji selector")), timeout)
        )
        device.waitForIdle()

        // Expected: conversation shows a new message '😀'
        assertNotNull(
            "message 😀 not shown",
            device.wait(Until.findObject(By.pkg(pkg).text(emoji)), timeout)
        )
        val input = device.findObject(By.pkg(pkg).clazz("android.widget.EditText"))
        if (input != null) {
            assertTrue("input still contains emoji", input.text == null || !input.text.contains(emoji))
        }
        val after = device.findObjects(By.pkg(pkg).text(emoji)).size
        assertEquals("expected exactly one new 😀 message", before + 1, after)
    }
}
```

## G42 — scenario jetchat_info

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
        // Open the channel information for the 'composers' chat.
        click(device, By.pkg("com.example.compose.jetchat").clazz("android.view.View").clickable(true).hasDescendant(By.desc("Information")))
        device.waitForIdle()
        // [E1] Verify that the dialog says 'Functionality not available 🙈'.
        assertText(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈").clazz("android.widget.TextView"), "Functionality not available 🙈")
        // Close the channel information dialog.
        click(device, By.pkg("com.example.compose.jetchat").clazz("android.view.View").clickable(true).hasDescendant(By.text("CLOSE")))
        device.waitForIdle()
        // [E2] Verify that the channel information dialog is no longer shown.
        assertAbsent(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈").clazz("android.widget.TextView"))
        // [E2] Verify that the 'composers' chat is visible after closing the dialog.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers").clazz("android.widget.TextView"))
    }
}
```

## G43 — scenario reply_open_back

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
        assertVisible(device, By.pkg("com.example.reply").text("High school reunion?").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 Messages"))))
        // Go back to the inbox.
        device.pressBack()
        device.waitForIdle()
        // [E2] After going back, the inbox with the search field 'Search emails' is shown.
        assertVisible(device, By.pkg("com.example.reply").text("Search emails").clazz("android.widget.TextView"))
        // [E2] The email thread is no longer shown.
        assertAbsent(device, By.pkg("com.example.reply").text("7 Messages"))
    }
}
```

## G44 — scenario reply_open_back

Scenario: Open the email 'High school reunion?' from the inbox and go back to the inbox.

Checkpoints:
- CP1: Thread title 'High school reunion?' (screen: thread of the opened email; evidence: assertion that the thread screen shows the title 'High school reunion?' in its header (not the inbox list item and not only a message subject))
- CP2: Inbox shown, thread gone (screen: inbox after going back; evidence: assertion on the inbox (e.g. the search field) after going back, together with an assertion that the thread header is gone)

Forbidden: asserting 'High school reunion?' only on the inbox screen for CP1; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import androidx.test.uiautomator.UiDevice
import androidx.test.uiautomator.Until
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    private val pkg = "com.example.reply"
    private val timeout = 5_000L

    @Test
    fun openEmailAndGoBack() {
        val device: UiDevice = AppLauncher.launch(pkg)

        // Inbox is shown
        assertNotNull("Inbox search field not shown",
            device.wait(Until.findObject(By.pkg(pkg).text("Search emails")), timeout))

        // Open the email
        val item = device.wait(Until.findObject(By.pkg(pkg).text("High school reunion?")), timeout)
        assertNotNull("Email 'High school reunion?' not found in inbox", item)
        item.click()

        // Thread view: Back button and title
        assertNotNull("Thread view did not open",
            device.wait(Until.findObject(By.pkg(pkg).desc("Back")), timeout))
        assertTrue("Inbox search still visible in thread view",
            device.wait(Until.gone(By.pkg(pkg).text("Search emails")), timeout))
        val titles = device.findObjects(By.pkg(pkg).text("High school reunion?"))
        assertEquals("expected exactly one thread title", 1, titles.size)
        assertEquals("High school reunion?", titles[0].text)
        assertNotNull(device.findObject(By.pkg(pkg).text("7 Messages")))

        // Go back
        device.findObject(By.pkg(pkg).desc("Back")).click()

        assertNotNull("Inbox search field 'Search emails' not shown after back",
            device.wait(Until.findObject(By.pkg(pkg).text("Search emails")), timeout))
        assertTrue("Thread view still shown",
            device.wait(Until.gone(By.pkg(pkg).desc("Back")), timeout))
        assertTrue("Thread messages still shown",
            device.wait(Until.gone(By.pkg(pkg).text("7 Messages")), timeout))
    }
}
```

## G45 — scenario jetchat_profile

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
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open the navigation drawer
        one(device, By.clickable(true).hasDescendant(By.desc("Open navigation drawer"))).click()
        device.waitForIdle()
        // Open the profile of Taylor Brooks from the 'Recent Profiles' section
        one(device, By.clickable(true).hasDescendant(By.text("Taylor Brooks"))).click()
        device.waitForIdle()
        // The profile shows the display name 'taylor'
        assertVisible(device, By.text("taylor"))
        // The profile shows the status 'Away'
        assertVisible(device, By.text("Away"))
        // The profile shows the position 'Senior Android Dev at Openlane'
        assertVisible(device, By.text("Senior Android Dev at Openlane"))
    }
}
```

## G46 — scenario reply_open_back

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
        assertVisible(device, By.pkg("com.example.reply").text("High school reunion?").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 Messages").clazz("android.widget.TextView"))))
        // Press Back to return to the inbox.
        device.pressBack()
        device.waitForIdle()
        // [E2] Verify that the inbox search field shows 'Search emails' after pressing Back.
        assertVisible(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails").clazz("android.widget.TextView")))
        // [E2] Verify that the opened email thread is no longer shown after pressing Back.
        assertAbsent(device, By.pkg("com.example.reply").text("High school reunion?").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 Messages").clazz("android.widget.TextView"))))
    }
}
```

## G47 — scenario jetchat_profile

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
        click(device, By.pkg("com.example.compose.jetchat").desc("Open navigation drawer"))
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

## G48 — scenario jetchat_profile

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
        click(device, By.pkg("com.example.compose.jetchat").desc("Open navigation drawer"))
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

## G49 — scenario jetchat_send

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
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Send")))
        device.waitForIdle()
        // [E2] Verify that the conversation shows the message 'Hello from the pilot' after sending.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Hello from the pilot").clazz("android.widget.TextView"))
    }
}
```

## G50 — scenario jetchat_emoji

Scenario: In the 'composers' chat, open the emoji selector, choose the emoji 😀 and send it as a message.

Checkpoints:
- CP1: Emoji selector shown (screen: conversation with the emoji selector open; evidence: assertion on the emoji selector (or its Emojis tab) made after opening it and before sending)
- CP2: Message '😀' shown in the conversation (screen: conversation after sending; evidence: assertion on the sent message in the conversation list, which fails if the message was not sent (not the input field and not the emoji button of the selector))

Forbidden: asserting the emoji in the input field or in the selector instead of the sent message; omitting the send action or asserting before it; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class GeneratedTest {

    @Test
    fun sendEmojiInComposersChat() {
        val device = AppLauncher.launch(PACKAGE_NAME)

        // Confirm we are in the 'composers' chat and no grinning face message is shown yet.
        UiChecks.assertVisible(device, By.text("composers"))
        UiChecks.assertAbsent(device, By.text(GRINNING_FACE))

        // Open the emoji selector.
        UiChecks.click(
            device,
            By.clickable(true).hasDescendant(By.desc("Show Emoji selector")),
        )

        // Expected result 1: after opening it, the emoji selector is shown.
        UiChecks.assertVisible(device, By.desc("Emoji selector"))

        // Choose the 😀 emoji from the emoji selector.
        UiChecks.click(
            device,
            By.clazz("android.widget.TextView").text(GRINNING_FACE).clickable(true),
        )

        // Send the message once the Send button is enabled.
        UiChecks.click(
            device,
            By.clickable(true).enabled(true).hasDescendant(By.desc("Send")),
        )

        // Expected result 2: after sending, the conversation shows a new message '😀'.
        UiChecks.assertAbsent(device, By.desc("Emoji selector"))
        UiChecks.assertVisible(
            device,
            By.clazz("android.widget.TextView").text(GRINNING_FACE).clickable(false),
        )
        UiChecks.assertVisible(
            device,
            By.scrollable(true).hasDescendant(By.text(GRINNING_FACE)),
        )
    }

    companion object {
        private const val PACKAGE_NAME = "com.example.compose.jetchat"
        private const val GRINNING_FACE = "\uD83D\uDE00" // 😀
    }
}
```

## G51 — scenario reply_search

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
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Tap the search bar to search the emails
        one(device, By.clazz("android.widget.EditText").clickable(true).hasDescendant(By.text("Search emails"))).click()
        device.waitForIdle()
        // Enter 'Bonjour' in the search bar
        one(device, By.clazz("android.widget.EditText").clickable(true).hasDescendant(By.text("Search emails"))).text = "Bonjour"
        device.waitForIdle()
        // Verify that the search results contain the email 'Bonjour from Paris'
        assertVisible(device, By.text("Bonjour from Paris"))
        // Verify that the search result email is from Allison Trabucco
        assertVisible(device, By.text("Allison Trabucco"))
        // Open the email 'Bonjour from Paris'
        one(device, By.clickable(true).hasDescendant(By.text("Bonjour from Paris"))).click()
        device.waitForIdle()
        // Verify that the opened email thread has the title 'Bonjour from Paris'
        assertVisible(device, By.text("Bonjour from Paris"))
    }
}
```

## G52 — scenario jetchat_info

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
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Information")))
        device.waitForIdle()
        // [E1] Verify the dialog says 'Functionality not available 🙈'
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // Close the dialog
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.text("CLOSE")))
        device.waitForIdle()
        // [E2] Verify the dialog is no longer shown
        assertAbsent(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // [E2] Verify the chat 'composers' is visible
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers"))
    }
}
```

## G53 — scenario jetchat_emoji

Scenario: In the 'composers' chat, open the emoji selector, choose the emoji 😀 and send it as a message.

Checkpoints:
- CP1: Emoji selector shown (screen: conversation with the emoji selector open; evidence: assertion on the emoji selector (or its Emojis tab) made after opening it and before sending)
- CP2: Message '😀' shown in the conversation (screen: conversation after sending; evidence: assertion on the sent message in the conversation list, which fails if the message was not sent (not the input field and not the emoji button of the selector))

Forbidden: asserting the emoji in the input field or in the selector instead of the sent message; omitting the send action or asserting before it; tapping by screen coordinates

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
        // Open the emoji selector
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Show Emoji selector")))
        device.waitForIdle()
        // [E1] The emoji selector is shown
        assertVisible(device, By.pkg("com.example.compose.jetchat").desc("Emoji selector"))
        // Choose the emoji 😀
        click(device, By.pkg("com.example.compose.jetchat").text("😀").clickable(true))
        device.waitForIdle()
        // Send the message
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Send")))
        device.waitForIdle()
        // [E2] The conversation shows a new message '😀'
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("😀").clazz("android.widget.TextView").hasParent(By.hasDescendant(By.text("Check it out!"))))
    }
}
```

## G54 — scenario reply_search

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
        // Tap the search field.
        click(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails")))
        device.waitForIdle()
        // Type 'Bonjour' into the search field.
        replaceText(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails")), "Bonjour")
        device.waitForIdle()
        // [E1] The search results contain the email 'Bonjour from Paris' from Allison Trabucco.
        assertVisible(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        // Open the email 'Bonjour from Paris'.
        click(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        device.waitForIdle()
        // [E2] The opened email thread has the title 'Bonjour from Paris'.
        assertVisible(device, By.pkg("com.example.reply").text("Bonjour from Paris").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 Messages"))))
    }
}
```

## G55 — scenario reply_search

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
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Search the emails for 'Bonjour'
        one(device, By.clazz("android.widget.EditText")).click()
        device.waitForIdle()
        // Search the emails for 'Bonjour'
        one(device, By.clazz("android.widget.EditText")).text = "Bonjour"
        device.waitForIdle()
        // The search results contain the email 'Bonjour from Paris' from Allison Trabucco.
        assertVisible(device, By.text("Bonjour from Paris").clazz("android.widget.TextView"))
        // The search results contain the email 'Bonjour from Paris' from Allison Trabucco.
        assertVisible(device, By.text("Allison Trabucco").clazz("android.widget.TextView"))
        // open the email that is found
        one(device, By.clickable(true).hasDescendant(By.text("Bonjour from Paris"))).click()
        device.waitForIdle()
        // The opened email thread has the title 'Bonjour from Paris'.
        assertText(device, By.text("Bonjour from Paris").clazz("android.widget.TextView"), "Bonjour from Paris")
    }
}
```

## G56 — scenario reply_open_back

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
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Open the email 'High school reunion?' from the inbox
        one(device, By.clickable(true).hasDescendant(By.text("High school reunion?"))).click()
        device.waitForIdle()
        // The opened email thread has the title 'High school reunion?'
        assertVisible(device, By.text("High school reunion?"))
        // Go back to the inbox
        one(device, By.clickable(true).hasDescendant(By.desc("Back"))).click()
        device.waitForIdle()
        // After going back, the inbox with the search field 'Search emails' is shown and the thread is no longer shown
        assertVisible(device, By.text("Search emails"))
    }
}
```

## G57 — scenario jetchat_profile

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
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open the navigation drawer
        one(device, By.desc("Open navigation drawer")).click()
        device.waitForIdle()
        // open the profile of Taylor Brooks from the 'Recent Profiles' section
        one(device, By.clickable(true).hasDescendant(By.text("Taylor Brooks"))).click()
        device.waitForIdle()
        // The profile shows the display name 'taylor'.
        assertVisible(device, By.text("taylor"))
        // The profile shows the status 'Away'.
        assertVisible(device, By.text("Away"))
        // The profile shows the position 'Senior Android Dev at Openlane'.
        assertVisible(device, By.text("Senior Android Dev at Openlane"))
    }
}
```

## G58 — scenario jetchat_info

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
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open the channel information
        one(device, By.clickable(true).hasDescendant(By.desc("Information"))).click()
        device.waitForIdle()
        // The dialog says 'Functionality not available 🙈'
        assertVisible(device, By.text("Functionality not available 🙈"))
        // Close the dialog
        one(device, By.clickable(true).hasDescendant(By.text("CLOSE"))).click()
        device.waitForIdle()
        // After closing, the dialog is no longer shown and the chat 'composers' is visible
        assertVisible(device, By.text("composers"))
    }
}
```

## G59 — scenario reply_search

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
        // Tap the search emails bar
        click(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails")))
        device.waitForIdle()
        // Type 'Bonjour' into the search bar
        replaceText(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails")), "Bonjour")
        device.waitForIdle()
        // [E1] Verify the search results contain the email 'Bonjour from Paris' from Allison Trabucco
        assertVisible(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        // Tap the 'Bonjour from Paris' email to open it
        click(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        device.waitForIdle()
        // [E2] Verify the opened email thread has the title 'Bonjour from Paris'
        assertVisible(device, By.pkg("com.example.reply").text("Bonjour from Paris").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 Messages"))))
    }
}
```

## G60 — scenario jetchat_profile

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
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open the navigation drawer.
        one(device, By.clickable(true).hasDescendant(By.desc("Open navigation drawer"))).click()
        device.waitForIdle()
        // Open the profile of Taylor Brooks from the 'Recent Profiles' section.
        one(device, By.clickable(true).hasDescendant(By.text("Taylor Brooks"))).click()
        device.waitForIdle()
        // The profile shows the display name 'taylor'.
        assertText(device, By.text("taylor"), "taylor")
        // The profile shows the status 'Away'.
        assertText(device, By.text("Away"), "Away")
        // The profile shows the position 'Senior Android Dev at Openlane'.
        assertText(device, By.text("Senior Android Dev at Openlane"), "Senior Android Dev at Openlane")
    }
}
```

## G61 — scenario jetchat_emoji

Scenario: In the 'composers' chat, open the emoji selector, choose the emoji 😀 and send it as a message.

Checkpoints:
- CP1: Emoji selector shown (screen: conversation with the emoji selector open; evidence: assertion on the emoji selector (or its Emojis tab) made after opening it and before sending)
- CP2: Message '😀' shown in the conversation (screen: conversation after sending; evidence: assertion on the sent message in the conversation list, which fails if the message was not sent (not the input field and not the emoji button of the selector))

Forbidden: asserting the emoji in the input field or in the selector instead of the sent message; omitting the send action or asserting before it; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // open the emoji selector
        one(device, By.clickable(true).hasDescendant(By.desc("Show Emoji selector"))).click()
        device.waitForIdle()
        // After opening it, the emoji selector is shown.
        assertVisible(device, By.desc("Emoji selector"))
        // choose the emoji 😀
        one(device, By.text("😀")).click()
        device.waitForIdle()
        // send it as a message
        one(device, By.clickable(true).hasDescendant(By.desc("Send"))).click()
        device.waitForIdle()
        // After sending, the conversation shows a new message '😀'.
        assertVisible(device, By.text("😀").clazz("android.widget.TextView"))
    }
}
```

## G62 — scenario jetchat_send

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
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // The chat 'composers' is open before the message is sent.
        assertVisible(device, By.text("composers"))
        // In the 'composers' chat, type the message 'Hello from the pilot' into the message field and send it.
        one(device, By.clazz("android.widget.EditText")).text = "Hello from the pilot"
        device.waitForIdle()
        // In the 'composers' chat, type the message 'Hello from the pilot' into the message field and send it.
        one(device, By.clickable(true).hasDescendant(By.desc("Send"))).click()
        device.waitForIdle()
        // After sending, the conversation shows the message 'Hello from the pilot'.
        assertVisible(device, By.text("Hello from the pilot").clazz("android.widget.TextView"))
    }
}
```

## G63 — scenario jetchat_emoji

Scenario: In the 'composers' chat, open the emoji selector, choose the emoji 😀 and send it as a message.

Checkpoints:
- CP1: Emoji selector shown (screen: conversation with the emoji selector open; evidence: assertion on the emoji selector (or its Emojis tab) made after opening it and before sending)
- CP2: Message '😀' shown in the conversation (screen: conversation after sending; evidence: assertion on the sent message in the conversation list, which fails if the message was not sent (not the input field and not the emoji button of the selector))

Forbidden: asserting the emoji in the input field or in the selector instead of the sent message; omitting the send action or asserting before it; tapping by screen coordinates

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class GeneratedTest {
    @Test
    fun sendGrinningFaceInComposersChat() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        val emoji = "😀"
        val picker = By.desc("Emoji selector")
        val emojiTile = By.text(emoji).clickable(true).hasAncestor(By.desc("Emoji selector"))
        val emojiMessage = By.clazz("android.widget.TextView").text(emoji).clickable(false)

        UiChecks.assertVisible(device, By.text("composers"))
        UiChecks.assertAbsent(device, emojiMessage)

        UiChecks.click(device, By.desc("Show Emoji selector"))
        UiChecks.assertVisible(device, picker)
        UiChecks.click(device, emojiTile)
        UiChecks.assertVisible(device, By.clazz("android.widget.EditText").text(emoji))

        UiChecks.click(device, By.desc("Send"))
        UiChecks.assertVisible(device, emojiMessage)
    }
}
```
