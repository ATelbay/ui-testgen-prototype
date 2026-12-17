package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import androidx.test.uiautomator.Direction
import androidx.test.uiautomator.Until
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class Reply_open_back_A_codex_g1 {
    @Test
    fun opensReunionThreadAndReturnsToInbox() {
        val appPackage = "com.example.reply"
        val subject = "High school reunion?"
        val device = AppLauncher.launch(appPackage)

        val searchField = By.pkg(appPackage).text("Search emails")
            .hasAncestor(By.clazz("android.widget.EditText"))
        val inboxList = By.pkg(appPackage).scrollable(true)
        val inboxSubject = By.pkg(appPackage).text(subject).hasAncestor(inboxList)

        UiChecks.assertVisible(device, searchField)
        if (!device.hasObject(inboxSubject)) {
            UiChecks.one(device, inboxList)
                .scrollUntil(Direction.DOWN, Until.findObject(By.text(subject)))
        }
        UiChecks.click(device, inboxSubject)

        val threadToolbar = By.pkg(appPackage)
            .hasDescendant(By.desc("Back"), 2)
            .hasDescendant(By.desc("More options"), 2)
        // The inbox row and the thread title share the same subject text.
        val threadTitle = By.pkg(appPackage).text(subject).hasAncestor(threadToolbar, 2)
        UiChecks.assertVisible(device, threadTitle)
        UiChecks.click(device, By.pkg(appPackage).clickable(true).hasChild(By.desc("Back")))

        UiChecks.assertVisible(device, searchField)
        UiChecks.assertAbsent(device, threadToolbar)
    }
}
