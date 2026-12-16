package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks.assertText
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

/** Generated from Test IR, scenario reply_open_back. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Reply_open_back_C_codex_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Open the email 'High school reunion?' from the inbox.
        one(device, By.clickable(true).hasDescendant(By.text("High school reunion?"))).click()
        device.waitForIdle()
        // The opened email thread has the title 'High school reunion?'.
        assertText(device, By.text("High school reunion?").clazz("android.widget.TextView"), "High school reunion?")
        // Go back to the inbox.
        device.pressBack()
        device.waitForIdle()
        // After going back, the inbox with the search field 'Search emails' is shown and the thread is no longer shown.
        assertVisible(device, By.clazz("android.widget.EditText").hasDescendant(By.text("Search emails")))
        // Verify that 'High school reunion?' is shown as an inbox row after closing the thread.
        assertVisible(device, By.clazz("android.view.View").clickable(true).hasDescendant(By.text("High school reunion?")))
    }
}
