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

/** Generated from Test IR, scenario jetchat_send. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Jetchat_send_C2_codex_g1 {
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
