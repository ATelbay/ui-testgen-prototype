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

/** Generated from Test IR, scenario reply_open_back. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Reply_open_back_C2_claude_g1_R {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Open the email 'High school reunion?' from the inbox.
        click(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("High school reunion?")))
        device.waitForIdle()
        // [E1] The opened email thread has the title 'High school reunion?'.
        assertVisible(device, By.pkg("com.example.reply").text("High school reunion?").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 messages"))))
        // Go back to the inbox.
        device.pressBack()
        device.waitForIdle()
        // [E2] After going back, the inbox with the search field 'Search emails' is shown.
        assertVisible(device, By.pkg("com.example.reply").text("Search emails").clazz("android.widget.TextView"))
        // [E2] The email thread is no longer shown.
        assertAbsent(device, By.pkg("com.example.reply").text("7 messages"))
    }
}
