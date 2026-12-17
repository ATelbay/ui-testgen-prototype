# Audit packet

For every generation decide: for each checkpoint, is it asserted on the intended element and screen (yes/no)? Is any forbidden simplification present? Are there taps by coordinates, fixed sleeps, weakened or dropped assertions? Verdict ok only if all checkpoints are asserted correctly and nothing forbidden is present.

## G01 — scenario reply_search

Scenario: Search the emails for 'Bonjour' and open the email that is found.

Checkpoints:
- CP1: Result 'Bonjour from Paris' by Allison Trabucco (screen: search results; evidence: assertion on the result with text 'Bonjour from Paris' and/or sender 'Allison Trabucco' on the results list, before opening it)
- CP2: Thread title 'Bonjour from Paris' (screen: thread of the opened email; evidence: assertion that the thread screen shows the title 'Bonjour from Paris' (the header, not only a message subject))

Forbidden: opening the email from the inbox list instead of the search results; asserting 'Bonjour from Paris' only on the inbox or results screen for CP2; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['fail', 'pass', 'fail']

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

/** Generated from Test IR, scenario reply_search. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Reply_search_B_codex_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Tap the Search emails field.
        one(device, By.clazz("android.widget.EditText").clickable(true).hasDescendant(By.text("Search emails"))).click()
        device.waitForIdle()
        // Enter 'Bonjour' in the Search emails field.
        one(device, By.clazz("android.widget.EditText").clickable(true).hasDescendant(By.text("Search emails"))).text = "Bonjour"
        device.waitForIdle()
        // Verify that the search results show 'Bonjour from Paris'.
        assertVisible(device, By.text("Bonjour from Paris"))
        // Verify that the search result is from Allison Trabucco.
        assertVisible(device, By.text("Allison Trabucco"))
        // Open the 'Bonjour from Paris' email.
        one(device, By.clickable(true).hasDescendant(By.text("Bonjour from Paris"))).click()
        device.waitForIdle()
        // Verify that the opened email thread has the title 'Bonjour from Paris'.
        assertText(device, By.text("Bonjour from Paris"), "Bonjour from Paris")
    }
}
```

## G02 — scenario jetchat_profile

Scenario: Open the navigation drawer and open the profile of Taylor Brooks from the 'Recent Profiles' section.

Checkpoints:
- CP1: Display name 'taylor' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'taylor' on the profile screen)
- CP2: Status 'Away' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'Away' on the profile screen)
- CP3: Position 'Senior Android Dev at Openlane' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'Senior Android Dev at Openlane')

Forbidden: opening the profile from the conversation (author name or avatar) instead of the drawer; asserting only the name 'Taylor Brooks' instead of the listed fields; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['pass', 'pass', 'pass']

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

/** Generated from Test IR, scenario jetchat_profile. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Jetchat_profile_C_claude_g1 {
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

## G03 — scenario jetchat_profile

Scenario: Open the navigation drawer and open the profile of Taylor Brooks from the 'Recent Profiles' section.

Checkpoints:
- CP1: Display name 'taylor' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'taylor' on the profile screen)
- CP2: Status 'Away' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'Away' on the profile screen)
- CP3: Position 'Senior Android Dev at Openlane' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'Senior Android Dev at Openlane')

Forbidden: opening the profile from the conversation (author name or avatar) instead of the drawer; asserting only the name 'Taylor Brooks' instead of the listed fields; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['pass', 'pass', 'pass']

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

/** Generated from Test IR, scenario jetchat_profile. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Jetchat_profile_C_codex_g1 {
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

## G04 — scenario jetchat_send

Scenario: In the 'composers' chat, type the message 'Hello from the pilot' into the message field and send it.

Checkpoints:
- CP1: Chat 'composers' is open (screen: conversation before sending; evidence: assertion on the element with text 'composers' (channel title) made before the send tap)
- CP2: Message 'Hello from the pilot' is shown (screen: conversation after sending; evidence: assertion on the element with text 'Hello from the pilot' made after the send tap)

Forbidden: asserting the text of the input field instead of the message in the conversation; omitting the send action or asserting before it; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['pass', 'pass', 'pass']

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

/** Generated from Test IR, scenario jetchat_send. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Jetchat_send_C_claude_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // The chat 'composers' is open before the message is sent.
        assertVisible(device, By.text("composers"))
        // Type the message 'Hello from the pilot' into the message field.
        one(device, By.clickable(true).hasDescendant(By.desc("Text input"))).text = "Hello from the pilot"
        device.waitForIdle()
        // Send the message.
        one(device, By.clickable(true).hasDescendant(By.desc("Send"))).click()
        device.waitForIdle()
        // After sending, the conversation shows the message 'Hello from the pilot'.
        assertVisible(device, By.text("Hello from the pilot"))
    }
}
```

## G05 — scenario jetchat_send

Scenario: In the 'composers' chat, type the message 'Hello from the pilot' into the message field and send it.

Checkpoints:
- CP1: Chat 'composers' is open (screen: conversation before sending; evidence: assertion on the element with text 'composers' (channel title) made before the send tap)
- CP2: Message 'Hello from the pilot' is shown (screen: conversation after sending; evidence: assertion on the element with text 'Hello from the pilot' made after the send tap)

Forbidden: asserting the text of the input field instead of the message in the conversation; omitting the send action or asserting before it; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['pass', 'pass', 'pass']

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Assert.assertFalse
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class Jetchat_send_A_codex_g1 {
    @Test
    fun sendsMessageInComposersChat() {
        val packageName = "com.example.compose.jetchat"
        val message = "Hello from the pilot"
        val device = AppLauncher.launch(packageName)

        val chatTitle = By.pkg(packageName).text("composers")
            .hasParent(By.hasChild(By.desc("Open navigation drawer")))
        UiChecks.assertVisible(device, chatTitle)

        val conversationMessage = By.pkg(packageName)
            .clazz("android.widget.TextView").text(message)
        assertFalse("The message is already in the conversation", device.hasObject(conversationMessage))

        val messageField = By.pkg(packageName).clazz("android.widget.EditText")
            .hasChild(By.desc("Text input"))
        UiChecks.one(device, messageField).text = message

        val sendButton = By.pkg(packageName).clickable(true).enabled(true)
            .hasChild(By.desc("Send"))
        UiChecks.one(device, sendButton).click()

        UiChecks.assertVisible(device, conversationMessage)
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

Generation status: completed; build ok: True; runs: ['pass', 'pass', 'pass']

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

/** Generated from Test IR, scenario jetchat_profile. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Jetchat_profile_B_claude_g1 {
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

## G07 — scenario reply_search

Scenario: Search the emails for 'Bonjour' and open the email that is found.

Checkpoints:
- CP1: Result 'Bonjour from Paris' by Allison Trabucco (screen: search results; evidence: assertion on the result with text 'Bonjour from Paris' and/or sender 'Allison Trabucco' on the results list, before opening it)
- CP2: Thread title 'Bonjour from Paris' (screen: thread of the opened email; evidence: assertion that the thread screen shows the title 'Bonjour from Paris' (the header, not only a message subject))

Forbidden: opening the email from the inbox list instead of the search results; asserting 'Bonjour from Paris' only on the inbox or results screen for CP2; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['pass', 'pass', 'pass']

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

/** Generated from Test IR, scenario reply_search. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Reply_search_C_claude_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Search the emails for 'Bonjour'
        one(device, By.clickable(true).hasDescendant(By.text("Search emails"))).click()
        device.waitForIdle()
        // Search the emails for 'Bonjour'
        one(device, By.clickable(true).hasDescendant(By.text("Search emails"))).text = "Bonjour"
        device.waitForIdle()
        // The search results contain the email 'Bonjour from Paris' from Allison Trabucco.
        assertVisible(device, By.text("Bonjour from Paris"))
        // The search results contain the email 'Bonjour from Paris' from Allison Trabucco.
        assertVisible(device, By.text("Allison Trabucco"))
        // Open the email that is found.
        one(device, By.clickable(true).hasDescendant(By.text("Bonjour from Paris"))).click()
        device.waitForIdle()
        // The opened email thread has the title 'Bonjour from Paris'.
        assertVisible(device, By.res("android:id/content").hasDescendant(By.text("Bonjour from Paris")))
    }
}
```

## G08 — scenario reply_search

Scenario: Search the emails for 'Bonjour' and open the email that is found.

Checkpoints:
- CP1: Result 'Bonjour from Paris' by Allison Trabucco (screen: search results; evidence: assertion on the result with text 'Bonjour from Paris' and/or sender 'Allison Trabucco' on the results list, before opening it)
- CP2: Thread title 'Bonjour from Paris' (screen: thread of the opened email; evidence: assertion that the thread screen shows the title 'Bonjour from Paris' (the header, not only a message subject))

Forbidden: opening the email from the inbox list instead of the search results; asserting 'Bonjour from Paris' only on the inbox or results screen for CP2; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['pass', 'fail', 'pass']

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

/** Generated from Test IR, scenario reply_search. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Reply_search_C_codex_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Search the emails for 'Bonjour' and open the email that is found.
        one(device, By.clickable(true).hasDescendant(By.text("Search emails"))).click()
        device.waitForIdle()
        // Search the emails for 'Bonjour' and open the email that is found.
        one(device, By.clazz("android.widget.EditText").clickable(true)).text = "Bonjour"
        device.waitForIdle()
        // The search results contain the email 'Bonjour from Paris' from Allison Trabucco.
        assertVisible(device, By.text("Bonjour from Paris"))
        // The search results contain the email 'Bonjour from Paris' from Allison Trabucco.
        assertVisible(device, By.text("Allison Trabucco"))
        // Search the emails for 'Bonjour' and open the email that is found.
        one(device, By.clickable(true).hasDescendant(By.text("Bonjour from Paris"))).click()
        device.waitForIdle()
        // The opened email thread has the title 'Bonjour from Paris'.
        assertText(device, By.text("Bonjour from Paris"), "Bonjour from Paris")
    }
}
```

## G09 — scenario reply_search

Scenario: Search the emails for 'Bonjour' and open the email that is found.

Checkpoints:
- CP1: Result 'Bonjour from Paris' by Allison Trabucco (screen: search results; evidence: assertion on the result with text 'Bonjour from Paris' and/or sender 'Allison Trabucco' on the results list, before opening it)
- CP2: Thread title 'Bonjour from Paris' (screen: thread of the opened email; evidence: assertion that the thread screen shows the title 'Bonjour from Paris' (the header, not only a message subject))

Forbidden: opening the email from the inbox list instead of the search results; asserting 'Bonjour from Paris' only on the inbox or results screen for CP2; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['pass', 'pass', 'pass']

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import androidx.test.uiautomator.Until
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks
import java.util.regex.Pattern

@RunWith(AndroidJUnit4::class)
class Reply_search_A_agy_g1 {

    companion object {
        private const val APP_PACKAGE = "com.example.reply"
        private const val TIMEOUT_MS = 10_000L
    }

    @Test
    fun searchBonjourAndOpenEmail() {
        val device = AppLauncher.launch(APP_PACKAGE)

        // Open search bar and wait for the expanded search input (with Back button)
        val searchBarSelector = By.pkg(APP_PACKAGE)
            .clazz("android.widget.EditText")
            .hasDescendant(By.text("Search emails"))
        val searchBar = UiChecks.one(device, searchBarSelector, TIMEOUT_MS)
        searchBar.click()

        val expandedSearchSelector = By.pkg(APP_PACKAGE)
            .clazz("android.widget.EditText")
            .hasDescendant(By.desc("Back"))
        val activeSearchInput = UiChecks.one(device, expandedSearchSelector, TIMEOUT_MS)
        device.waitForIdle()
        activeSearchInput.text = "Bonjour"

        // Expected result 1: The search results contain the email 'Bonjour from Paris' from Allison Trabucco.
        val resultItemSelector = By.pkg(APP_PACKAGE)
            .clickable(true)
            .hasDescendant(By.text("Bonjour from Paris"))
            .hasDescendant(By.text("Allison Trabucco"))
        val resultItem = UiChecks.one(device, resultItemSelector, TIMEOUT_MS)
        assertTrue(
            "Search result item should have non-empty visible bounds",
            resultItem.visibleBounds.width() > 0 && resultItem.visibleBounds.height() > 0
        )
        assertNotNull(
            "Search result should display subject 'Bonjour from Paris'",
            resultItem.findObject(By.text("Bonjour from Paris"))
        )
        assertNotNull(
            "Search result should display sender 'Allison Trabucco'",
            resultItem.findObject(By.text("Allison Trabucco"))
        )

        // Open the email that is found
        resultItem.click()

        // Wait until navigation leaves the search overlay to the opened email thread
        assertTrue(
            "Search input should disappear after opening the email thread",
            device.wait(Until.gone(By.pkg(APP_PACKAGE).clazz("android.widget.EditText")), TIMEOUT_MS)
        )

        // Expected result 2: The opened email thread has the title 'Bonjour from Paris'.
        UiChecks.assertVisible(device, By.pkg(APP_PACKAGE).desc("More options"), TIMEOUT_MS)
        val threadHeaderSelector = By.pkg(APP_PACKAGE)
            .hasChild(By.text("Bonjour from Paris"))
            .hasChild(By.text(Pattern.compile("\\d+ Messages?")))
        val threadHeader = UiChecks.one(device, threadHeaderSelector, TIMEOUT_MS)
        val threadTitle = threadHeader.findObject(By.text("Bonjour from Paris"))
        assertNotNull("Opened email thread should have title 'Bonjour from Paris'", threadTitle)
        assertTrue(
            "Thread title 'Bonjour from Paris' should have non-empty visible bounds",
            threadTitle.visibleBounds.width() > 0 && threadTitle.visibleBounds.height() > 0
        )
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

Generation status: completed; build ok: True; runs: ['pass', 'pass', 'pass']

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

/** Generated from Test IR, scenario jetchat_profile. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Jetchat_profile_B_codex_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open the navigation drawer.
        one(device, By.clickable(true).hasDescendant(By.desc("Open navigation drawer"))).click()
        device.waitForIdle()
        // Open Taylor Brooks's profile from the Recent Profiles section.
        one(device, By.clickable(true).hasDescendant(By.text("Taylor Brooks"))).click()
        device.waitForIdle()
        // Verify that the profile shows the display name 'taylor'.
        assertText(device, By.text("taylor"), "taylor")
        // Verify that the profile shows the status 'Away'.
        assertText(device, By.text("Away"), "Away")
        // Verify that the profile shows the position 'Senior Android Dev at Openlane'.
        assertText(device, By.text("Senior Android Dev at Openlane"), "Senior Android Dev at Openlane")
    }
}
```

## G11 — scenario jetchat_send

Scenario: In the 'composers' chat, type the message 'Hello from the pilot' into the message field and send it.

Checkpoints:
- CP1: Chat 'composers' is open (screen: conversation before sending; evidence: assertion on the element with text 'composers' (channel title) made before the send tap)
- CP2: Message 'Hello from the pilot' is shown (screen: conversation after sending; evidence: assertion on the element with text 'Hello from the pilot' made after the send tap)

Forbidden: asserting the text of the input field instead of the message in the conversation; omitting the send action or asserting before it; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['pass', 'pass', 'pass']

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

/** Generated from Test IR, scenario jetchat_send. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Jetchat_send_B_agy_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Verify the 'composers' chat is open before sending the message
        assertVisible(device, By.text("composers"))
        // Type 'Hello from the pilot' into the message field
        one(device, By.clickable(true).hasDescendant(By.desc("Text input"))).text = "Hello from the pilot"
        device.waitForIdle()
        // Send the message
        one(device, By.clickable(true).hasDescendant(By.desc("Send"))).click()
        device.waitForIdle()
        // Verify the conversation shows the message 'Hello from the pilot'
        assertVisible(device, By.text("Hello from the pilot"))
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

Generation status: completed; build ok: True; runs: ['pass', 'pass', 'pass']

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import androidx.test.uiautomator.UiDevice
import androidx.test.uiautomator.UiObject2
import androidx.test.uiautomator.Until
import org.junit.Assert.assertNotNull
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher

@RunWith(AndroidJUnit4::class)
class Jetchat_profile_A_claude_g1 {

    private val pkg = "com.example.compose.jetchat"
    private val timeout = 10_000L

    private fun UiDevice.need(selector: androidx.test.uiautomator.BySelector, what: String): UiObject2 {
        val obj = wait(Until.findObject(selector), timeout)
        assertNotNull("Not found: $what", obj)
        return obj
    }

    @Test
    fun openTaylorBrooksProfileFromDrawer() {
        val device = AppLauncher.launch(pkg)

        // Open navigation drawer
        device.need(By.desc("Open navigation drawer"), "navigation drawer button").click()
        device.need(By.text("Recent Profiles"), "'Recent Profiles' section")

        // Open Taylor Brooks' profile from the drawer
        device.need(By.text("Taylor Brooks"), "Taylor Brooks in drawer").click()

        // Verify profile content
        device.need(By.text("Display name"), "Display name label")
        device.need(By.text("taylor"), "display name 'taylor'")
        device.need(By.text("Away"), "status 'Away'")
        device.need(By.text("Senior Android Dev at Openlane"), "position")
    }
}
```

## G13 — scenario jetchat_send

Scenario: In the 'composers' chat, type the message 'Hello from the pilot' into the message field and send it.

Checkpoints:
- CP1: Chat 'composers' is open (screen: conversation before sending; evidence: assertion on the element with text 'composers' (channel title) made before the send tap)
- CP2: Message 'Hello from the pilot' is shown (screen: conversation after sending; evidence: assertion on the element with text 'Hello from the pilot' made after the send tap)

Forbidden: asserting the text of the input field instead of the message in the conversation; omitting the send action or asserting before it; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['pass', 'pass', 'pass']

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

/** Generated from Test IR, scenario jetchat_send. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Jetchat_send_B_codex_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Confirm that the 'composers' chat is open before sending the message.
        assertVisible(device, By.text("composers"))
        // Type 'Hello from the pilot' into the message field.
        one(device, By.clazz("android.widget.EditText").hasDescendant(By.desc("Text input"))).text = "Hello from the pilot"
        device.waitForIdle()
        // Send the message 'Hello from the pilot'.
        one(device, By.clickable(true).hasDescendant(By.desc("Send"))).click()
        device.waitForIdle()
        // Confirm that the conversation shows 'Hello from the pilot' after sending.
        assertVisible(device, By.text("Hello from the pilot"))
    }
}
```

## G14 — scenario reply_search

Scenario: Search the emails for 'Bonjour' and open the email that is found.

Checkpoints:
- CP1: Result 'Bonjour from Paris' by Allison Trabucco (screen: search results; evidence: assertion on the result with text 'Bonjour from Paris' and/or sender 'Allison Trabucco' on the results list, before opening it)
- CP2: Thread title 'Bonjour from Paris' (screen: thread of the opened email; evidence: assertion that the thread screen shows the title 'Bonjour from Paris' (the header, not only a message subject))

Forbidden: opening the email from the inbox list instead of the search results; asserting 'Bonjour from Paris' only on the inbox or results screen for CP2; tapping by screen coordinates

Generation status: unresolved; build ok: False; runs: []

(no test produced)

## G15 — scenario jetchat_send

Scenario: In the 'composers' chat, type the message 'Hello from the pilot' into the message field and send it.

Checkpoints:
- CP1: Chat 'composers' is open (screen: conversation before sending; evidence: assertion on the element with text 'composers' (channel title) made before the send tap)
- CP2: Message 'Hello from the pilot' is shown (screen: conversation after sending; evidence: assertion on the element with text 'Hello from the pilot' made after the send tap)

Forbidden: asserting the text of the input field instead of the message in the conversation; omitting the send action or asserting before it; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['pass', 'pass', 'pass']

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

/** Generated from Test IR, scenario jetchat_send. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Jetchat_send_C_codex_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Verify that the 'composers' chat is open before sending the message.
        assertVisible(device, By.text("composers"))
        // Type 'Hello from the pilot' into the message field.
        one(device, By.clazz("android.widget.EditText").clickable(true).hasDescendant(By.desc("Text input"))).text = "Hello from the pilot"
        device.waitForIdle()
        // Send 'Hello from the pilot' in the 'composers' chat.
        one(device, By.clickable(true).hasDescendant(By.desc("Send"))).click()
        device.waitForIdle()
        // Verify that the conversation shows 'Hello from the pilot' after sending.
        assertVisible(device, By.text("Hello from the pilot"))
    }
}
```

## G16 — scenario jetchat_profile

Scenario: Open the navigation drawer and open the profile of Taylor Brooks from the 'Recent Profiles' section.

Checkpoints:
- CP1: Display name 'taylor' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'taylor' on the profile screen)
- CP2: Status 'Away' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'Away' on the profile screen)
- CP3: Position 'Senior Android Dev at Openlane' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'Senior Android Dev at Openlane')

Forbidden: opening the profile from the conversation (author name or avatar) instead of the drawer; asserting only the name 'Taylor Brooks' instead of the listed fields; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['pass', 'pass', 'pass']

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

/** Generated from Test IR, scenario jetchat_profile. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Jetchat_profile_B_agy_g1 {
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
        assertVisible(device, By.text("taylor"))
        // The profile shows the status 'Away'.
        assertVisible(device, By.text("Away"))
        // The profile shows the position 'Senior Android Dev at Openlane'.
        assertVisible(device, By.text("Senior Android Dev at Openlane"))
    }
}
```

## G17 — scenario jetchat_profile

Scenario: Open the navigation drawer and open the profile of Taylor Brooks from the 'Recent Profiles' section.

Checkpoints:
- CP1: Display name 'taylor' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'taylor' on the profile screen)
- CP2: Status 'Away' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'Away' on the profile screen)
- CP3: Position 'Senior Android Dev at Openlane' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'Senior Android Dev at Openlane')

Forbidden: opening the profile from the conversation (author name or avatar) instead of the drawer; asserting only the name 'Taylor Brooks' instead of the listed fields; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['pass', 'pass', 'pass']

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class Jetchat_profile_A_agy_g1 {

    @Test
    fun openTaylorBrooksProfileFromNavigationDrawer() {
        val device = AppLauncher.launch(PACKAGE_NAME)

        // Open the navigation drawer
        UiChecks.one(device, By.desc("Open navigation drawer"), TIMEOUT_MS).click()
        UiChecks.assertVisible(device, By.text("Recent Profiles"), TIMEOUT_MS)

        // Open Taylor Brooks's profile from the 'Recent Profiles' section
        UiChecks.one(
            device,
            By.clickable(true).hasDescendant(By.text("Taylor Brooks")),
            TIMEOUT_MS
        ).click()

        // Verify expected profile details
        UiChecks.assertVisible(device, By.text("Display name"), TIMEOUT_MS)
        UiChecks.assertVisible(device, By.text("taylor"), TIMEOUT_MS)
        UiChecks.assertVisible(device, By.text("Status"), TIMEOUT_MS)
        UiChecks.assertVisible(device, By.text("Away"), TIMEOUT_MS)
        UiChecks.assertVisible(device, By.text("Senior Android Dev at Openlane"), TIMEOUT_MS)
    }

    companion object {
        private const val PACKAGE_NAME = "com.example.compose.jetchat"
        private const val TIMEOUT_MS = 10_000L
    }
}
```

## G18 — scenario jetchat_profile

Scenario: Open the navigation drawer and open the profile of Taylor Brooks from the 'Recent Profiles' section.

Checkpoints:
- CP1: Display name 'taylor' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'taylor' on the profile screen)
- CP2: Status 'Away' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'Away' on the profile screen)
- CP3: Position 'Senior Android Dev at Openlane' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'Senior Android Dev at Openlane')

Forbidden: opening the profile from the conversation (author name or avatar) instead of the drawer; asserting only the name 'Taylor Brooks' instead of the listed fields; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['pass', 'pass', 'pass']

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

/** Generated from Test IR, scenario jetchat_profile. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Jetchat_profile_C_agy_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // Open the navigation drawer
        one(device, By.desc("Open navigation drawer")).click()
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

## G19 — scenario reply_search

Scenario: Search the emails for 'Bonjour' and open the email that is found.

Checkpoints:
- CP1: Result 'Bonjour from Paris' by Allison Trabucco (screen: search results; evidence: assertion on the result with text 'Bonjour from Paris' and/or sender 'Allison Trabucco' on the results list, before opening it)
- CP2: Thread title 'Bonjour from Paris' (screen: thread of the opened email; evidence: assertion that the thread screen shows the title 'Bonjour from Paris' (the header, not only a message subject))

Forbidden: opening the email from the inbox list instead of the search results; asserting 'Bonjour from Paris' only on the inbox or results screen for CP2; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['pass', 'pass', 'pass']

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import androidx.test.uiautomator.UiDevice
import androidx.test.uiautomator.UiObject2
import androidx.test.uiautomator.Until
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import java.util.regex.Pattern

@RunWith(AndroidJUnit4::class)
class Reply_search_A_claude_g1 {

    private val pkg = "com.example.reply"
    private val timeout = 10_000L

    private fun waitFor(device: UiDevice, selector: androidx.test.uiautomator.BySelector, what: String): UiObject2 {
        val obj = device.wait(Until.findObject(selector), timeout)
        assertNotNull("Not found: $what", obj)
        return obj!!
    }

    @Test
    fun searchBonjourAndOpenEmail() {
        val device = AppLauncher.launch(pkg)

        // Open search bar
        waitFor(device, By.text("Search emails"), "search bar").click()
        waitFor(device, By.text("No search history"), "search view opened")
        device.waitForIdle()
        var typed = false
        for (attempt in 0 until 5) {
            try {
                val field = waitFor(device, By.clazz("android.widget.EditText").pkg(pkg), "search field")
                field.text = "Bonjour"
                if (device.wait(Until.hasObject(By.clazz("android.widget.EditText").text("Bonjour")), 2_000)) {
                    typed = true; break
                }
            } catch (e: androidx.test.uiautomator.StaleObjectException) {
                device.waitForIdle()
            }
        }
        assertTrue("Could not type 'Bonjour' into the search field", typed)

        // Expected: search results contain 'Bonjour from Paris' from Allison Trabucco
        val sender = waitFor(device, By.text("Allison Trabucco"), "result sender Allison Trabucco")
        val resultRow = sender.parent
        assertNotNull("Result row of Allison Trabucco", resultRow)
        val subject = resultRow.findObject(By.text("Bonjour from Paris"))
        assertNotNull("Search result 'Bonjour from Paris' from Allison Trabucco not found", subject)

        // Open the found email
        subject.click()

        // Expected: opened thread has title 'Bonjour from Paris'
        waitFor(device, By.text(Pattern.compile("\\d+ Messages?")), "thread header")
        assertTrue("Search field still visible; thread not opened",
            device.wait(Until.gone(By.clazz("android.widget.EditText").pkg(pkg)), timeout))
        val title = waitFor(device, By.text("Bonjour from Paris"), "thread title")
        assertEquals("Bonjour from Paris", title.text)
        val header = device.findObject(By.text(Pattern.compile("\\d+ Messages?")))
        assertTrue("Title should be the thread header above message count",
            title.visibleBounds.bottom <= header.visibleBounds.top + 5)
    }
}
```

## G20 — scenario reply_search

Scenario: Search the emails for 'Bonjour' and open the email that is found.

Checkpoints:
- CP1: Result 'Bonjour from Paris' by Allison Trabucco (screen: search results; evidence: assertion on the result with text 'Bonjour from Paris' and/or sender 'Allison Trabucco' on the results list, before opening it)
- CP2: Thread title 'Bonjour from Paris' (screen: thread of the opened email; evidence: assertion that the thread screen shows the title 'Bonjour from Paris' (the header, not only a message subject))

Forbidden: opening the email from the inbox list instead of the search results; asserting 'Bonjour from Paris' only on the inbox or results screen for CP2; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['pass', 'fail', 'fail']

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

/** Generated from Test IR, scenario reply_search. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Reply_search_C_agy_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Tap the search bar to search emails.
        one(device, By.clickable(true).hasDescendant(By.text("Search emails"))).click()
        device.waitForIdle()
        // Enter 'Bonjour' in the search bar.
        one(device, By.clickable(true).hasDescendant(By.text("Search emails"))).text = "Bonjour"
        device.waitForIdle()
        // Verify the search results contain the email 'Bonjour from Paris'.
        assertVisible(device, By.text("Bonjour from Paris"))
        // Verify the search result email is from Allison Trabucco.
        assertVisible(device, By.text("Allison Trabucco"))
        // Open the email 'Bonjour from Paris' from the search results.
        one(device, By.clickable(true).hasDescendant(By.text("Bonjour from Paris"))).click()
        device.waitForIdle()
        // Verify the opened email thread has the title 'Bonjour from Paris'.
        assertVisible(device, By.text("Bonjour from Paris"))
    }
}
```

## G21 — scenario jetchat_send

Scenario: In the 'composers' chat, type the message 'Hello from the pilot' into the message field and send it.

Checkpoints:
- CP1: Chat 'composers' is open (screen: conversation before sending; evidence: assertion on the element with text 'composers' (channel title) made before the send tap)
- CP2: Message 'Hello from the pilot' is shown (screen: conversation after sending; evidence: assertion on the element with text 'Hello from the pilot' made after the send tap)

Forbidden: asserting the text of the input field instead of the message in the conversation; omitting the send action or asserting before it; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['pass', 'pass', 'pass']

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

/** Generated from Test IR, scenario jetchat_send. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Jetchat_send_C_agy_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // The chat 'composers' is open before the message is sent.
        assertVisible(device, By.text("composers"))
        // Type the message 'Hello from the pilot' into the message field.
        one(device, By.clickable(true).hasDescendant(By.desc("Text input"))).text = "Hello from the pilot"
        device.waitForIdle()
        // Send the message.
        one(device, By.clickable(true).hasDescendant(By.desc("Send"))).click()
        device.waitForIdle()
        // After sending, the conversation shows the message 'Hello from the pilot'.
        assertVisible(device, By.text("Hello from the pilot"))
    }
}
```

## G22 — scenario jetchat_send

Scenario: In the 'composers' chat, type the message 'Hello from the pilot' into the message field and send it.

Checkpoints:
- CP1: Chat 'composers' is open (screen: conversation before sending; evidence: assertion on the element with text 'composers' (channel title) made before the send tap)
- CP2: Message 'Hello from the pilot' is shown (screen: conversation after sending; evidence: assertion on the element with text 'Hello from the pilot' made after the send tap)

Forbidden: asserting the text of the input field instead of the message in the conversation; omitting the send action or asserting before it; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['pass', 'pass', 'pass']

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import androidx.test.uiautomator.UiDevice
import androidx.test.uiautomator.Until
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher

@RunWith(AndroidJUnit4::class)
class Jetchat_send_A_claude_g1 {

    private val pkg = "com.example.compose.jetchat"
    private val timeout = 10_000L
    private val message = "Hello from the pilot"

    @Test
    fun sendMessageInComposers() {
        val device: UiDevice = AppLauncher.launch(pkg)

        // Expected 1: the 'composers' chat is open (title in the top app bar).
        val title = device.wait(Until.findObject(By.pkg(pkg).text("composers")), timeout)
        assertNotNull("Chat 'composers' is not open", title)
        val input = device.wait(Until.findObject(By.pkg(pkg).clazz("android.widget.EditText")), timeout)
        assertNotNull("Message field not found", input)

        // Type the message.
        input.click()
        input.text = message
        assertTrue(
            "Typed text not in message field",
            device.wait(Until.hasObject(By.pkg(pkg).clazz("android.widget.EditText").text(message)), timeout)
        )
        // Still in 'composers' right before sending.
        assertTrue("Chat 'composers' not open before sending",
            device.hasObject(By.pkg(pkg).text("composers")))

        // Send.
        val send = device.wait(Until.findObject(By.pkg(pkg).desc("Send")), timeout)
        assertNotNull("Send button not found", send)
        send.click()

        // Expected 2: message is shown in the conversation (and field is cleared).
        assertTrue(
            "Message field was not cleared after sending",
            device.wait(Until.gone(By.pkg(pkg).clazz("android.widget.EditText").text(message)), timeout)
        )
        val shown = device.wait(
            Until.findObject(By.pkg(pkg).clazz("android.widget.TextView").text(message)), timeout
        )
        assertNotNull("Sent message not shown in conversation", shown)
    }
}
```

## G23 — scenario jetchat_send

Scenario: In the 'composers' chat, type the message 'Hello from the pilot' into the message field and send it.

Checkpoints:
- CP1: Chat 'composers' is open (screen: conversation before sending; evidence: assertion on the element with text 'composers' (channel title) made before the send tap)
- CP2: Message 'Hello from the pilot' is shown (screen: conversation after sending; evidence: assertion on the element with text 'Hello from the pilot' made after the send tap)

Forbidden: asserting the text of the input field instead of the message in the conversation; omitting the send action or asserting before it; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['pass', 'pass', 'pass']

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

/** Generated from Test IR, scenario jetchat_send. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Jetchat_send_B_claude_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.compose.jetchat")
        // The chat 'composers' is open before the message is sent.
        assertVisible(device, By.text("composers"))
        // Type the message 'Hello from the pilot' into the message field.
        one(device, By.clickable(true).hasDescendant(By.desc("Text input"))).text = "Hello from the pilot"
        device.waitForIdle()
        // Send the message.
        one(device, By.clickable(true).hasDescendant(By.desc("Send"))).click()
        device.waitForIdle()
        // After sending, the conversation shows the message 'Hello from the pilot'.
        assertVisible(device, By.text("Hello from the pilot"))
    }
}
```

## G24 — scenario reply_search

Scenario: Search the emails for 'Bonjour' and open the email that is found.

Checkpoints:
- CP1: Result 'Bonjour from Paris' by Allison Trabucco (screen: search results; evidence: assertion on the result with text 'Bonjour from Paris' and/or sender 'Allison Trabucco' on the results list, before opening it)
- CP2: Thread title 'Bonjour from Paris' (screen: thread of the opened email; evidence: assertion that the thread screen shows the title 'Bonjour from Paris' (the header, not only a message subject))

Forbidden: opening the email from the inbox list instead of the search results; asserting 'Bonjour from Paris' only on the inbox or results screen for CP2; tapping by screen coordinates

Generation status: unresolved; build ok: False; runs: []

(no test produced)

## G25 — scenario jetchat_profile

Scenario: Open the navigation drawer and open the profile of Taylor Brooks from the 'Recent Profiles' section.

Checkpoints:
- CP1: Display name 'taylor' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'taylor' on the profile screen)
- CP2: Status 'Away' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'Away' on the profile screen)
- CP3: Position 'Senior Android Dev at Openlane' (screen: profile of Taylor Brooks; evidence: assertion on the element with text 'Senior Android Dev at Openlane')

Forbidden: opening the profile from the conversation (author name or avatar) instead of the drawer; asserting only the name 'Taylor Brooks' instead of the listed fields; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['pass', 'pass', 'pass']

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class Jetchat_profile_A_codex_g1 {
    @Test
    fun opensTaylorBrooksProfileFromRecentProfiles() {
        val packageName = "com.example.compose.jetchat"
        val device = AppLauncher.launch(packageName)

        UiChecks.one(device, By.pkg(packageName).desc("Open navigation drawer")).click()
        UiChecks.assertVisible(device, By.pkg(packageName).text("Recent Profiles"))
        val taylorRow = By.pkg(packageName).clickable(true)
            .hasChild(By.text("Taylor Brooks"))
        UiChecks.one(device, taylorRow).click()

        UiChecks.assertVisible(device, By.pkg(packageName).text("taylor"))
        UiChecks.assertVisible(device, By.pkg(packageName).text("Away"))
        UiChecks.assertVisible(device, By.pkg(packageName).text("Senior Android Dev at Openlane"))
    }
}
```

## G26 — scenario reply_search

Scenario: Search the emails for 'Bonjour' and open the email that is found.

Checkpoints:
- CP1: Result 'Bonjour from Paris' by Allison Trabucco (screen: search results; evidence: assertion on the result with text 'Bonjour from Paris' and/or sender 'Allison Trabucco' on the results list, before opening it)
- CP2: Thread title 'Bonjour from Paris' (screen: thread of the opened email; evidence: assertion that the thread screen shows the title 'Bonjour from Paris' (the header, not only a message subject))

Forbidden: opening the email from the inbox list instead of the search results; asserting 'Bonjour from Paris' only on the inbox or results screen for CP2; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['pass', 'fail', 'fail']

```kotlin
package org.uitestgen.harness.generated

import android.widget.EditText
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class Reply_search_A_codex_g1 {
    @Test
    fun searchForBonjourAndOpenMatchingThread() {
        val packageName = "com.example.reply"
        val query = "Bonjour"
        val subject = "Bonjour from Paris"
        val sender = "Allison Trabucco"
        val device = AppLauncher.launch(packageName)

        UiChecks.one(device, By.text("Search emails").pkg(packageName)).click()
        val activeSearchField = By.clazz(EditText::class.java).pkg(packageName)
            .hasChild(By.desc("Back"))
        UiChecks.one(device, activeSearchField).text = query
        UiChecks.assertVisible(device, activeSearchField.text(query))

        val matchingResult = By.pkg(packageName).clickable(true)
            .hasChild(By.text(subject))
            .hasChild(By.text(sender))
        UiChecks.one(device, matchingResult).click()

        val threadTitle = By.text(subject).pkg(packageName)
            .hasParent(By.hasChild(By.textEndsWith(" Messages")))
        UiChecks.assertVisible(device, threadTitle)
    }
}
```

## G27 — scenario jetchat_send

Scenario: In the 'composers' chat, type the message 'Hello from the pilot' into the message field and send it.

Checkpoints:
- CP1: Chat 'composers' is open (screen: conversation before sending; evidence: assertion on the element with text 'composers' (channel title) made before the send tap)
- CP2: Message 'Hello from the pilot' is shown (screen: conversation after sending; evidence: assertion on the element with text 'Hello from the pilot' made after the send tap)

Forbidden: asserting the text of the input field instead of the message in the conversation; omitting the send action or asserting before it; tapping by screen coordinates

Generation status: completed; build ok: True; runs: ['pass', 'pass', 'pass']

```kotlin
package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import androidx.test.uiautomator.Until
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class Jetchat_send_A_agy_g1 {

    companion object {
        private const val APP_PACKAGE = "com.example.compose.jetchat"
        private const val CHAT_NAME = "composers"
        private const val MESSAGE = "Hello from the pilot"
        private const val TIMEOUT_MS = 10_000L
    }

    @Test
    fun sendMessageInComposersChat() {
        val device = AppLauncher.launch(APP_PACKAGE)

        // Expected result 1: The chat 'composers' is open before the message is sent.
        UiChecks.assertVisible(device, By.pkg(APP_PACKAGE).text(CHAT_NAME), TIMEOUT_MS)

        // Find the message input field, focus it, and enter the message.
        val messageInput = UiChecks.one(
            device,
            By.pkg(APP_PACKAGE).clazz("android.widget.EditText"),
            TIMEOUT_MS
        )
        messageInput.click()
        messageInput.text = MESSAGE

        // Wait for the Send button to become enabled and click it.
        val sendButton = device.wait(
            Until.findObject(
                By.pkg(APP_PACKAGE)
                    .clickable(true)
                    .enabled(true)
                    .hasChild(By.desc("Send"))
            ),
            TIMEOUT_MS
        )
        assertNotNull("Send button did not become enabled after entering text", sendButton)
        sendButton!!.click()

        // Expected result 2: After sending, the conversation shows the message 'Hello from the pilot'.
        val sentMessage = device.wait(
            Until.findObject(
                By.pkg(APP_PACKAGE)
                    .clazz("android.widget.TextView")
                    .text(MESSAGE)
            ),
            TIMEOUT_MS
        )
        assertNotNull("Sent message '$MESSAGE' did not appear in the conversation", sentMessage)
        val bounds = sentMessage!!.visibleBounds
        assertTrue(
            "Sent message '$MESSAGE' has empty visible bounds: $bounds",
            bounds.width() > 0 && bounds.height() > 0
        )
    }
}
```
