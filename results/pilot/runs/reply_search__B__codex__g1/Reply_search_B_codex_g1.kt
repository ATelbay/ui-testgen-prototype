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
class Reply_search_B_codex_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Tap the Search emails field.
        one(device, By.clazz("android.widget.EditText").clickable(true).hasDescendant(By.text("Search emails"))).click()
        device.waitForIdle()
        // Enter 'Bonjour' in the Search emails field.
        one(device, By.clazz("android.widget.EditText").clickable(true).hasDescendant(By.text("Search emails"))).text = "Bonjour"
        device.waitForIdle()
        // Verify that the search results show 'Bonjour from Paris'.
        assertVisible(device, By.text("Bonjour from Paris"))
        // Verify that the search result is from Allison Trabucco.
        assertVisible(device, By.text("Allison Trabucco"))
        // Open the 'Bonjour from Paris' email.
        one(device, By.clickable(true).hasDescendant(By.text("Bonjour from Paris"))).click()
        device.waitForIdle()
        // Verify that the opened email thread has the title 'Bonjour from Paris'.
        assertText(device, By.text("Bonjour from Paris"), "Bonjour from Paris")
    }
}
