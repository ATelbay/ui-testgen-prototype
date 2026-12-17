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
class Jetchat_emoji_A_claude_g1 {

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
