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
