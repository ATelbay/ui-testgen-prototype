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
        // The chat 'composers' is open before the message is sent.
        assertVisible(device, By.text("composers").clazz("android.widget.TextView"))
        // In the 'composers' chat, type the message 'Hello from the pilot' into the message field and send it.
        one(device, By.clazz("android.widget.EditText").clickable(true).hasDescendant(By.desc("Text input"))).text = "Hello from the pilot"
        device.waitForIdle()
        // In the 'composers' chat, type the message 'Hello from the pilot' into the message field and send it.
        one(device, By.clickable(true).hasDescendant(By.desc("Send"))).click()
        device.waitForIdle()
        // After sending, the conversation shows the message 'Hello from the pilot'.
        assertVisible(device, By.text("Hello from the pilot").clazz("android.widget.TextView"))
    }
}
