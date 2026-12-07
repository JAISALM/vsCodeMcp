package com.jaisal.lesson;

import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.ObjectMapper;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.util.ArrayList;
import java.util.List;

/** L0 TRUTH (D393) — the shared JSONL ledger. One file, two thin clients
 *  (this Java API + the Python agent CLI) — no database, no divergence.
 *  Durability = git (the file is versioned; 22:30 MdDailyCommit pushes GitHub). */
public final class Ledger {
    private final Path path;
    private final ObjectMapper om;

    public Ledger(Path path, ObjectMapper om) {
        this.path = path;
        this.om = om;
    }

    public Path path() {
        return path;
    }

    public List<Episode> read() {
        List<Episode> out = new ArrayList<>();
        if (!Files.exists(path)) {
            return out;
        }
        try (var lines = Files.lines(path, StandardCharsets.UTF_8)) {
            lines.forEach(l -> {
                if (l.isBlank()) {
                    return;
                }
                try {
                    out.add(om.readValue(l, Episode.class));
                } catch (IOException e) {
                    throw new IllegalStateException("bad ledger line: " + l, e);
                }
            });
        } catch (IOException e) {
            throw new IllegalStateException(e);
        }
        return out;
    }

    /** Atomic-enough append (single machine, low volume): synchronized +
     *  CREATE|APPEND. Both languages share this file — keep lines one-JSON-per-line. */
    public synchronized void append(Episode ep) {
        try {
            if (path.getParent() != null) {
                Files.createDirectories(path.getParent());
            }
            String line = om.writeValueAsString(ep);
            Files.writeString(path, line + "\n", StandardCharsets.UTF_8,
                    StandardOpenOption.CREATE, StandardOpenOption.APPEND);
        } catch (IOException e) {
            throw new IllegalStateException(e);
        }
    }

    public List<Candidate> readCorpus(Path corpusPath) {
        try {
            byte[] bytes = Files.readAllBytes(corpusPath);
            return om.readValue(bytes, new TypeReference<List<Candidate>>() {
            });
        } catch (IOException e) {
            throw new IllegalStateException("cannot read corpus: " + corpusPath, e);
        }
    }

    public static ObjectMapper lessonMapper() {
        return new ObjectMapper()
                .configure(DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES, false);
    }
}
