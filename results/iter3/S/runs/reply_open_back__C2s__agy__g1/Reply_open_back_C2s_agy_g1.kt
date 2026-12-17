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
class Reply_open_back_C2s_agy_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Open the email 'High school reunion?' from the inbox
        click(device, By.pkg("com.example.reply").clickable(true).hasDescendant(By.text("High school reunion?")))
        device.waitForIdle()
        // [E1] Verify the opened email thread has the title 'High school reunion?'
        assertVisible(device, By.pkg("com.example.reply").text("High school reunion?").hasParent(By.hasDescendant(By.text("7 Messages"))))
        // Go back to the inbox
        click(device, By.pkg("com.example.reply").clickable(true).hasDescendant(By.desc("Back")))
        device.waitForIdle()
        // [E2] Verify the inbox with the search field 'Search emails' is shown
        assertVisible(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails")))
        // [E2] Verify the opened email thread is no longer shown
        assertAbsent(device, By.pkg("com.example.reply").text("High school reunion?").hasParent(By.hasDescendant(By.text("7 Messages"))))
    }
}
