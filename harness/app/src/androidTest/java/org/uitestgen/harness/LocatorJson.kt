package org.uitestgen.harness

import androidx.test.uiautomator.By
import androidx.test.uiautomator.BySelector
import org.json.JSONObject

/** Builds a BySelector from a Test IR locator (same contract as src/uitestgen/locator.py). */
object LocatorJson {
    fun toSelector(json: JSONObject): BySelector {
        var selector: BySelector? = null
        fun add(next: (BySelector?) -> BySelector) { selector = next(selector) }
        if (json.has("resource_id")) json.getString("resource_id").let { v -> add { it?.res(v) ?: By.res(v) } }
        if (json.has("text")) json.getString("text").let { v -> add { it?.text(v) ?: By.text(v) } }
        if (json.has("content_desc")) json.getString("content_desc").let { v -> add { it?.desc(v) ?: By.desc(v) } }
        if (json.has("class_name")) json.getString("class_name").let { v -> add { it?.clazz(v) ?: By.clazz(v) } }
        if (json.has("clickable")) json.getBoolean("clickable").let { v -> add { it?.clickable(v) ?: By.clickable(v) } }
        if (json.has("has_descendant")) {
            val inner = toSelector(json.getJSONObject("has_descendant"))
            add { it?.hasDescendant(inner) ?: By.hasDescendant(inner) }
        }
        return selector ?: error("empty locator: $json")
    }
}
