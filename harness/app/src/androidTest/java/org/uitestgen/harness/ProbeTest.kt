package org.uitestgen.harness

import android.os.Bundle
import android.util.Base64
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import androidx.test.uiautomator.UiDevice
import org.json.JSONArray
import org.json.JSONObject
import org.junit.Test
import org.junit.runner.RunWith

/**
 * Counts the matches of each locator on the CURRENT screen with UiDevice.findObjects,
 * without launching or touching the app. Used to check the snapshot-based validator
 * against UIAutomator itself. Locators are passed as base64-encoded JSON array in the
 * instrumentation argument "locators"; results come back as status lines "probe_<i>".
 */
@RunWith(AndroidJUnit4::class)
class ProbeTest {
    @Test
    fun probe() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val device = UiDevice.getInstance(instrumentation)
        val encoded = InstrumentationRegistry.getArguments().getString("locators") ?: return
        val locators = JSONArray(String(Base64.decode(encoded, Base64.DEFAULT), Charsets.UTF_8))
        val results = JSONArray()
        for (i in 0 until locators.length()) {
            val found = device.findObjects(LocatorJson.toSelector(locators.getJSONObject(i)))
            val bounds = JSONArray()
            for (obj in found) {
                val b = obj.visibleBounds
                bounds.put(JSONArray(listOf(b.left, b.top, b.right, b.bottom)))
            }
            results.put(JSONObject().put("i", i).put("count", found.size).put("bounds", bounds))
        }
        val status = Bundle()
        status.putString("probe_results", Base64.encodeToString(results.toString().toByteArray(), Base64.NO_WRAP))
        instrumentation.sendStatus(2, status)
    }
}
