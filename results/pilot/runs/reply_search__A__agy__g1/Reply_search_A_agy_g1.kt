package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import androidx.test.uiautomator.Until
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks
import java.util.regex.Pattern

@RunWith(AndroidJUnit4::class)
class Reply_search_A_agy_g1 {

    companion object {
        private const val APP_PACKAGE = "com.example.reply"
        private const val TIMEOUT_MS = 10_000L
    }

    @Test
    fun searchBonjourAndOpenEmail() {
        val device = AppLauncher.launch(APP_PACKAGE)

        // Open search bar and wait for the expanded search input (with Back button)
        val searchBarSelector = By.pkg(APP_PACKAGE)
            .clazz("android.widget.EditText")
            .hasDescendant(By.text("Search emails"))
        val searchBar = UiChecks.one(device, searchBarSelector, TIMEOUT_MS)
        searchBar.click()

        val expandedSearchSelector = By.pkg(APP_PACKAGE)
            .clazz("android.widget.EditText")
            .hasDescendant(By.desc("Back"))
        val activeSearchInput = UiChecks.one(device, expandedSearchSelector, TIMEOUT_MS)
        device.waitForIdle()
        activeSearchInput.text = "Bonjour"

        // Expected result 1: The search results contain the email 'Bonjour from Paris' from Allison Trabucco.
        val resultItemSelector = By.pkg(APP_PACKAGE)
            .clickable(true)
            .hasDescendant(By.text("Bonjour from Paris"))
            .hasDescendant(By.text("Allison Trabucco"))
        val resultItem = UiChecks.one(device, resultItemSelector, TIMEOUT_MS)
        assertTrue(
            "Search result item should have non-empty visible bounds",
            resultItem.visibleBounds.width() > 0 && resultItem.visibleBounds.height() > 0
        )
        assertNotNull(
            "Search result should display subject 'Bonjour from Paris'",
            resultItem.findObject(By.text("Bonjour from Paris"))
        )
        assertNotNull(
            "Search result should display sender 'Allison Trabucco'",
            resultItem.findObject(By.text("Allison Trabucco"))
        )

        // Open the email that is found
        resultItem.click()

        // Wait until navigation leaves the search overlay to the opened email thread
        assertTrue(
            "Search input should disappear after opening the email thread",
            device.wait(Until.gone(By.pkg(APP_PACKAGE).clazz("android.widget.EditText")), TIMEOUT_MS)
        )

        // Expected result 2: The opened email thread has the title 'Bonjour from Paris'.
        UiChecks.assertVisible(device, By.pkg(APP_PACKAGE).desc("More options"), TIMEOUT_MS)
        val threadHeaderSelector = By.pkg(APP_PACKAGE)
            .hasChild(By.text("Bonjour from Paris"))
            .hasChild(By.text(Pattern.compile("\\d+ Messages?")))
        val threadHeader = UiChecks.one(device, threadHeaderSelector, TIMEOUT_MS)
        val threadTitle = threadHeader.findObject(By.text("Bonjour from Paris"))
        assertNotNull("Opened email thread should have title 'Bonjour from Paris'", threadTitle)
        assertTrue(
            "Thread title 'Bonjour from Paris' should have non-empty visible bounds",
            threadTitle.visibleBounds.width() > 0 && threadTitle.visibleBounds.height() > 0
        )
    }
}
