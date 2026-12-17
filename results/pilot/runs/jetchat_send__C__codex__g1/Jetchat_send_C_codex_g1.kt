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
