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
