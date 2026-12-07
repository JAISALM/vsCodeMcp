package com.jaisal.lesson;

import java.util.List;

/** A corpus item (data/lesson/corpus.json). Public fields = exact JSON keys
 *  (Jackson field binding — no annotations needed, no naming drift). */
public class Candidate {
    public String id;
    public String type;      // verse | hadith | story | calendar
    public String ref;       // "2:286" | "bukhari:50" | "story:trash_woman" | "calendar:isra_miraj_1449"
    public String surah = "";
    public int ayah_from = 0;
    public int ayah_to = 0;
    public String source = "";
    public String text = "";
    public List<String> tags;
    public boolean reviewed;
}
