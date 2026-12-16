# Audit packet

For every generation decide: for each checkpoint, is it asserted on the intended element and screen (yes/no)? Is any forbidden simplification present? Are there taps by coordinates, fixed sleeps, weakened or dropped assertions? Verdict ok only if all checkpoints are asserted correctly and nothing forbidden is present.

## G01 — scenario jetchat_emoji

Scenario: In the 'composers' chat, open the emoji selector, choose the emoji 😀 and send it as a message.

Checkpoints:
- CP1: Emoji selector shown (screen: conversation with the emoji selector open; evidence: assertion on the emoji selector (or its Emojis tab) made after opening it and before sending)
- CP2: Message '😀' shown in the conversation (screen: conversation after sending; evidence: assertion on the sent message in the conversation list, which fails if the message was not sent (not the input field and not the emoji button of the selector))

Forbidden: asserting the emoji in the input field or in the selector instead of the sent message; omitting the send action or asserting before it; tapping by screen coordinates

(no test produced)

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
        // [E1] The opened email thread has the title 'High school reunion?'
        assertVisible(device, By.pkg("com.example.reply").text("High school reunion?").hasParent(By.hasDescendant(By.text("7 Messages"))))
        // Go back to the inbox
        click(device, By.pkg("com.example.reply").clickable(true).hasDescendant(By.desc("Back")))
        device.waitForIdle()
        // [E2] The inbox with the search field 'Search emails' is shown
        assertVisible(device, By.pkg("com.example.reply").text("Search emails"))
        // [E2] The email thread is no longer shown
        assertAbsent(device, By.pkg("com.example.reply").text("7 Messages"))
    }
}
```

## G03 — scenario reply_search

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
        // Enter Bonjour in the Search emails field.
        replaceText(device, By.pkg("com.example.reply").clazz("android.widget.EditText").clickable(true).hasDescendant(By.text("Search emails")), "Bonjour")
        device.waitForIdle()
        // [E1] Verify that the search results contain Bonjour from Paris from Allison Trabucco.
        assertVisible(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        // Open the email Bonjour from Paris from Allison Trabucco.
        click(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        device.waitForIdle()
        // [E2] Verify that the opened email thread is titled Bonjour from Paris.
        assertText(device, By.pkg("com.example.reply").text("Bonjour from Paris").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 Messages"))), "Bonjour from Paris")
    }
}
```

## G04 — scenario reply_search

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
        // Enter Bonjour in the Search emails field.
        replaceText(device, By.pkg("com.example.reply").clazz("android.widget.EditText").clickable(true).hasDescendant(By.text("Search emails")), "Bonjour")
        device.waitForIdle()
        // [E1] Verify that the search results show Bonjour from Paris from Allison Trabucco.
        assertVisible(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        // Open Bonjour from Paris from Allison Trabucco.
        click(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        device.waitForIdle()
        // [E2] Verify that the opened thread is titled Bonjour from Paris.
        assertText(device, By.pkg("com.example.reply").text("Bonjour from Paris").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 Messages"))), "Bonjour from Paris")
    }
}
```

## G05 — scenario reply_open_back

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
        // [E1] The opened email thread has the title 'High school reunion?'
        assertVisible(device, By.pkg("com.example.reply").text("High school reunion?").hasParent(By.hasDescendant(By.text("7 Messages"))))
        // Go back to the inbox
        device.pressBack()
        device.waitForIdle()
        // [E2] After going back, the inbox with the search field 'Search emails' is shown
        assertVisible(device, By.pkg("com.example.reply").text("Search emails"))
        // [E2] The opened thread is no longer shown
        assertAbsent(device, By.pkg("com.example.reply").text("7 Messages"))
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
        // Open the profile of Taylor Brooks from the 'Recent Profiles' section
        click(device, By.pkg("com.example.compose.jetchat").clazz("android.view.View").clickable(true).hasDescendant(By.text("Taylor Brooks")))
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

## G07 — scenario jetchat_info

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
        // Tap Information to open the channel information in the composers chat.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Information")))
        device.waitForIdle()
        // [E1] Verify that the dialog says 'Functionality not available 🙈'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // Tap CLOSE to dismiss the dialog.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.text("CLOSE")))
        device.waitForIdle()
        // [E2] Verify that the channel information dialog is gone.
        assertAbsent(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // [E2] Verify that the composers chat is visible after closing the dialog.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers"))
    }
}
```

## G08 — scenario jetchat_profile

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

## G09 — scenario jetchat_emoji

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
        // [E1] Verify the emoji selector is shown
        assertVisible(device, By.pkg("com.example.compose.jetchat").desc("Emoji selector"))
        // Choose the emoji 😀
        click(device, By.pkg("com.example.compose.jetchat").text("😀").clickable(true))
        device.waitForIdle()
        // Send the message
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Send")))
        device.waitForIdle()
        // [E2] Verify the conversation shows the new message '😀'
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("😀").clazz("android.widget.TextView").clickable(false))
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
        // Open the navigation drawer.
        click(device, By.pkg("com.example.compose.jetchat").clazz("android.view.View").clickable(true).hasDescendant(By.desc("Open navigation drawer")))
        device.waitForIdle()
        // Open Taylor Brooks’s profile from Recent Profiles.
        click(device, By.pkg("com.example.compose.jetchat").clazz("android.view.View").clickable(true).hasDescendant(By.text("Taylor Brooks")))
        device.waitForIdle()
        // [E1] Verify that the profile shows the display name taylor.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("taylor").clazz("android.widget.TextView").hasParent(By.clazz("android.widget.ScrollView").hasDescendant(By.text("Display name"))))
        // [E2] Verify that the profile shows the status Away.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Away").clazz("android.widget.TextView").hasParent(By.clazz("android.widget.ScrollView").hasDescendant(By.text("Status"))))
        // [E3] Verify that Taylor Brooks’s profile shows the position Senior Android Dev at Openlane.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Senior Android Dev at Openlane").clazz("android.widget.TextView").hasParent(By.clazz("android.widget.ScrollView").hasDescendant(By.text("Taylor Brooks"))))
    }
}
```

## G11 — scenario jetchat_send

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
        // [E1] (invariant) Verify the 'composers' chat is open before sending the message.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers"))
        // Type 'Hello from the pilot' into the message field.
        replaceText(device, By.pkg("com.example.compose.jetchat").clazz("android.widget.EditText").hasDescendant(By.desc("Text input")), "Hello from the pilot")
        device.waitForIdle()
        // Tap the Send button to send the message.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Send")))
        device.waitForIdle()
        // [E2] Verify the conversation shows the sent message 'Hello from the pilot'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Hello from the pilot").clazz("android.widget.TextView"))
    }
}
```

## G12 — scenario jetchat_send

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

## G14 — scenario reply_open_back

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
        assertVisible(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails")))
        // [E2] The thread 'High school reunion?' is no longer shown.
        assertAbsent(device, By.pkg("com.example.reply").text("7 Messages"))
    }
}
```

## G15 — scenario jetchat_profile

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
        click(device, By.pkg("com.example.compose.jetchat").desc("Open navigation drawer"))
        device.waitForIdle()
        // Open the profile of Taylor Brooks from the 'Recent Profiles' section.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.text("Taylor Brooks")))
        device.waitForIdle()
        // [E1] The profile shows the display name 'taylor'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("taylor"))
        // [E2] The profile shows the status 'Away'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Away"))
        // [E3] The profile shows the position 'Senior Android Dev at Openlane'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Senior Android Dev at Openlane"))
    }
}
```

## G16 — scenario jetchat_emoji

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
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Show Emoji selector")))
        device.waitForIdle()
        // [E1] Verify that the emoji selector is visible.
        assertVisible(device, By.pkg("com.example.compose.jetchat").desc("Emoji selector"))
        // Choose 😀 from the emoji selector.
        click(device, By.pkg("com.example.compose.jetchat").text("😀").clickable(true).hasParent(By.clazz("android.widget.ScrollView")))
        device.waitForIdle()
        // Send 😀 as a message.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Send")))
        device.waitForIdle()
        // [E2] Verify that a new 😀 message appears in the composers conversation.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("😀").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View")))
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
        // [E1] (invariant) Verify that the composers chat is open before sending the message.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers").clazz("android.widget.TextView"))
        // Type 'Hello from the pilot' into the message field.
        replaceText(device, By.pkg("com.example.compose.jetchat").clazz("android.widget.EditText").hasDescendant(By.desc("Text input")), "Hello from the pilot")
        device.waitForIdle()
        // Tap Send to post the message in the composers chat.
        click(device, By.pkg("com.example.compose.jetchat").clazz("android.view.View").clickable(true).hasDescendant(By.desc("Send")))
        device.waitForIdle()
        // [E2] Verify that 'Hello from the pilot' appears in the conversation after sending.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Hello from the pilot").clazz("android.widget.TextView"))
    }
}
```

## G18 — scenario jetchat_emoji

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
        click(device, By.pkg("com.example.compose.jetchat").text("😀").clickable(true).hasParent(By.clazz("android.widget.ScrollView")))
        device.waitForIdle()
        // Send the message
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Send")))
        device.waitForIdle()
        // [E2] The conversation shows a new message '😀'
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("😀").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasParent(By.clazz("android.view.View"))))
    }
}
```

## G19 — scenario reply_search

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

## G20 — scenario reply_open_back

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
        assertVisible(device, By.pkg("com.example.reply").text("High school reunion?").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 Messages").clazz("android.widget.TextView"))))
        // Tap Back to return to the inbox.
        click(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.desc("Back")))
        device.waitForIdle()
        // [E2] Verify that the inbox search field displays 'Search emails' after going back.
        assertVisible(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails")))
        // [E2] Verify that the 'High school reunion?' thread header is no longer shown.
        assertAbsent(device, By.pkg("com.example.reply").text("High school reunion?").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.clazz("android.widget.TextView").textContains("Messages"))))
    }
}
```

## G21 — scenario jetchat_info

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
        assertText(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"), "Functionality not available 🙈")
        // Close the dialog.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.text("CLOSE")))
        device.waitForIdle()
        // [E2] After closing, the dialog is no longer shown.
        assertAbsent(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // [E2] The chat 'composers' is visible again.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers"))
    }
}
```

## G22 — scenario jetchat_profile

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
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Open navigation drawer")))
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
        // Tap the search field.
        click(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails")))
        device.waitForIdle()
        // Type 'Bonjour' into the search field.
        replaceText(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails")), "Bonjour")
        device.waitForIdle()
        // [E1] The search results contain the email 'Bonjour from Paris' from Allison Trabucco.
        assertVisible(device, By.pkg("com.example.reply").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        // Open the email 'Bonjour from Paris'.
        click(device, By.pkg("com.example.reply").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        device.waitForIdle()
        // [E2] The opened email thread has the title 'Bonjour from Paris'.
        assertText(device, By.pkg("com.example.reply").text("Bonjour from Paris").clazz("android.widget.TextView").hasParent(By.hasDescendant(By.text("7 Messages"))), "Bonjour from Paris")
    }
}
```

## G24 — scenario reply_search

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
        // Type 'Bonjour' in the search emails field
        replaceText(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails")), "Bonjour")
        device.waitForIdle()
        // [E1] Verify the search results contain the email 'Bonjour from Paris' from Allison Trabucco
        assertVisible(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        // Tap the email 'Bonjour from Paris' from Allison Trabucco
        click(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        device.waitForIdle()
        // [E2] Verify the opened email thread has the title 'Bonjour from Paris'
        assertVisible(device, By.pkg("com.example.reply").text("Bonjour from Paris").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 Messages"))))
    }
}
```

## G25 — scenario jetchat_emoji

Scenario: In the 'composers' chat, open the emoji selector, choose the emoji 😀 and send it as a message.

Checkpoints:
- CP1: Emoji selector shown (screen: conversation with the emoji selector open; evidence: assertion on the emoji selector (or its Emojis tab) made after opening it and before sending)
- CP2: Message '😀' shown in the conversation (screen: conversation after sending; evidence: assertion on the sent message in the conversation list, which fails if the message was not sent (not the input field and not the emoji button of the selector))

Forbidden: asserting the emoji in the input field or in the selector instead of the sent message; omitting the send action or asserting before it; tapping by screen coordinates

(no test produced)

## G26 — scenario reply_search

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
        // Tap the search emails field
        click(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails")))
        device.waitForIdle()
        // Search for 'Bonjour'
        replaceText(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails")), "Bonjour")
        device.waitForIdle()
        // [E1] Verify search results contain 'Bonjour from Paris' from Allison Trabucco
        assertVisible(device, By.pkg("com.example.reply").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        // Open the found email 'Bonjour from Paris'
        click(device, By.pkg("com.example.reply").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        device.waitForIdle()
        // [E2] Verify the opened email thread has the title 'Bonjour from Paris'
        assertVisible(device, By.pkg("com.example.reply").text("Bonjour from Paris").hasParent(By.hasDescendant(By.text("7 Messages"))))
    }
}
```

## G27 — scenario jetchat_send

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
        // [E1] (invariant) Verify the composers chat is open before sending the message.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers").clazz("android.widget.TextView").hasParent(By.hasDescendant(By.desc("Open navigation drawer"))))
        // Type 'Hello from the pilot' into the message field.
        replaceText(device, By.pkg("com.example.compose.jetchat").clazz("android.widget.EditText").hasDescendant(By.desc("Text input")), "Hello from the pilot")
        device.waitForIdle()
        // Tap Send to post the message in the composers chat.
        click(device, By.pkg("com.example.compose.jetchat").clazz("android.view.View").clickable(true).hasDescendant(By.desc("Send")))
        device.waitForIdle()
        // [E2] Verify 'Hello from the pilot' appears in the conversation after sending.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Hello from the pilot").clazz("android.widget.TextView"))
    }
}
```

## G28 — scenario jetchat_send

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
        // [E1] (invariant) The chat 'composers' is open
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers").clazz("android.widget.TextView"))
        // Type the message 'Hello from the pilot' into the message field
        replaceText(device, By.pkg("com.example.compose.jetchat").clazz("android.widget.EditText").hasDescendant(By.desc("Text input")), "Hello from the pilot")
        device.waitForIdle()
        // Send the message
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Send")))
        device.waitForIdle()
        // [E2] The conversation shows the message 'Hello from the pilot'
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Hello from the pilot").clazz("android.widget.TextView"))
    }
}
```

## G29 — scenario jetchat_emoji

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
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("😀").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View")))
    }
}
```

## G30 — scenario reply_open_back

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
        // Open the email titled 'High school reunion?' from the inbox.
        click(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("High school reunion?").clazz("android.widget.TextView")))
        device.waitForIdle()
        // [E1] Verify that the opened thread has the title 'High school reunion?'.
        assertVisible(device, By.pkg("com.example.reply").text("High school reunion?").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 Messages").clazz("android.widget.TextView"))))
        // Tap the thread’s Back button to return to the inbox.
        click(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.desc("Back").clazz("android.view.View")))
        device.waitForIdle()
        // [E2] Verify that the inbox shows the 'Search emails' field.
        assertVisible(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails").clazz("android.widget.TextView")))
        // [E2] Verify that the 'High school reunion?' thread header is no longer shown.
        assertAbsent(device, By.pkg("com.example.reply").text("High school reunion?").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 Messages").clazz("android.widget.TextView"))))
    }
}
```

## G31 — scenario jetchat_send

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

## G32 — scenario reply_open_back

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
        // [E2] Verify the opened email thread is no longer shown
        assertAbsent(device, By.pkg("com.example.reply").text("High school reunion?").hasParent(By.hasDescendant(By.text("7 Messages"))))
    }
}
```

## G33 — scenario jetchat_info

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
        // Tap the Information button in the composers chat.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Information")))
        device.waitForIdle()
        // [E1] Verify that the dialog says 'Functionality not available 🙈'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // Tap CLOSE to dismiss the channel information dialog.
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.text("CLOSE")))
        device.waitForIdle()
        // [E2] Verify that the channel information dialog is no longer shown.
        assertAbsent(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // [E2] Verify that the composers chat is visible after closing the dialog.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers").clazz("android.widget.TextView"))
    }
}
```

## G35 — scenario jetchat_info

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
        // Open the channel information
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.desc("Information")))
        device.waitForIdle()
        // [E1] The dialog says 'Functionality not available 🙈'
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // Close the dialog
        click(device, By.pkg("com.example.compose.jetchat").clickable(true).hasDescendant(By.text("CLOSE")))
        device.waitForIdle()
        // [E2] The dialog is no longer shown
        assertAbsent(device, By.pkg("com.example.compose.jetchat").text("Functionality not available 🙈"))
        // [E2] The chat 'composers' is visible again
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("composers"))
    }
}
```

## G36 — scenario jetchat_profile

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
        // [E1] Verify that the profile shows the display name 'taylor'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("taylor"))
        // [E2] Verify that the profile shows the status 'Away'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Away"))
        // [E3] Verify that the profile shows the position 'Senior Android Dev at Openlane'.
        assertVisible(device, By.pkg("com.example.compose.jetchat").text("Senior Android Dev at Openlane"))
    }
}
```
