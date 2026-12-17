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
class Reply_open_back_C2_codex_g1_R {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Open the email 'High school reunion?' from the inbox.
        click(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("High school reunion?").clazz("android.widget.TextView")))
        device.waitForIdle()
        // [E1] Verify that the opened thread has the title 'High school reunion?'.
        assertVisible(device, By.pkg("com.example.reply").text("High school reunion?").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 messages").clazz("android.widget.TextView"))))
        // Press Back to return to the inbox.
        device.pressBack()
        device.waitForIdle()
        // [E2] Verify that the inbox search field shows 'Search emails' after pressing Back.
        assertVisible(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails").clazz("android.widget.TextView")))
        // [E2] Verify that the opened email thread is no longer shown after pressing Back.
        assertAbsent(device, By.pkg("com.example.reply").text("High school reunion?").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 messages").clazz("android.widget.TextView"))))
    }
}
