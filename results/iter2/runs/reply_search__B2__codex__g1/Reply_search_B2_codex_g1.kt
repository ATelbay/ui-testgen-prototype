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
class Reply_search_B2_codex_g1 {
    @Test
    fun scenario() {
        val device = AppLauncher.launch("com.example.reply")
        // Tap the search field to start searching emails.
        click(device, By.pkg("com.example.reply").clazz("android.widget.EditText").clickable(true).hasDescendant(By.text("Search emails")))
        device.waitForIdle()
        // Enter Bonjour in the email search field.
        replaceText(device, By.pkg("com.example.reply").clazz("android.widget.EditText").clickable(true).hasDescendant(By.text("Search emails")), "Bonjour")
        device.waitForIdle()
        // [E1] Verify that the search results contain the email 'Bonjour from Paris' from Allison Trabucco.
        assertVisible(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        // Open the email 'Bonjour from Paris' from Allison Trabucco.
        click(device, By.pkg("com.example.reply").clazz("android.view.View").clickable(true).hasDescendant(By.text("Bonjour from Paris")).hasDescendant(By.text("Allison Trabucco")))
        device.waitForIdle()
        // [E2] Verify that the opened email thread is titled 'Bonjour from Paris'.
        assertText(device, By.pkg("com.example.reply").text("Bonjour from Paris").clazz("android.widget.TextView").hasParent(By.clazz("android.view.View").hasDescendant(By.text("7 Messages"))), "Bonjour from Paris")
    }
}
