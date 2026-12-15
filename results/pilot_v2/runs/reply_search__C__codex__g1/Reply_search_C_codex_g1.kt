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
