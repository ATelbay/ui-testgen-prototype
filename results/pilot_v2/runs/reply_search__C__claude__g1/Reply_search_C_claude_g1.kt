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
