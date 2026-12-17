package org.uitestgen.harness.generated

import android.widget.EditText
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class Reply_search_A_codex_g1 {
    @Test
    fun searchForBonjourAndOpenMatchingThread() {
        val packageName = "com.example.reply"
        val query = "Bonjour"
        val subject = "Bonjour from Paris"
        val sender = "Allison Trabucco"
        val device = AppLauncher.launch(packageName)

        UiChecks.one(device, By.text("Search emails").pkg(packageName)).click()
        val activeSearchField = By.clazz(EditText::class.java).pkg(packageName)
            .hasChild(By.desc("Back"))
        UiChecks.one(device, activeSearchField).text = query
        UiChecks.assertVisible(device, activeSearchField.text(query))

        val matchingResult = By.pkg(packageName).clickable(true)
            .hasChild(By.text(subject))
            .hasChild(By.text(sender))
        UiChecks.one(device, matchingResult).click()

        val threadTitle = By.text(subject).pkg(packageName)
            .hasParent(By.hasChild(By.textEndsWith(" Messages")))
        UiChecks.assertVisible(device, threadTitle)
    }
}
