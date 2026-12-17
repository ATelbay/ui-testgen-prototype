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

/** Generated from Test IR, scenario reply_search. Do not edit by hand. */
@RunWith(AndroidJUnit4::class)
class Reply_search_C2s_agy_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Tap the search emails field
        click(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails")))
        device.waitForIdle()
        // Search for 'Bonjour'
        replaceText(device, By.pkg("com.example.reply").clazz("android.widget.EditText").hasDescendant(By.text("Search emails")), "Bonjour")
        device.waitForIdle()
        // [E1] Verify search results contain 'Bonjour from Paris' from Allison Trabucco
        assertVisible(device, By.pkg("com.example.reply").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        // Open the found email 'Bonjour from Paris'
        click(device, By.pkg("com.example.reply").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        device.waitForIdle()
        // [E2] Verify the opened email thread has the title 'Bonjour from Paris'
        assertVisible(device, By.pkg("com.example.reply").text("Bonjour from Paris").hasParent(By.hasDescendant(By.text("7 Messages"))))
    }
}
