package com.jaisal.lesson;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

/** lesson-api — channel 1 (learnhadithAndQuranDaily) daily engine API.
 *  Contract (D393): context -> corpus -> interval/overlap gates -> TOP-5 ->
 *  AUTHOR PICKS 1 FROM THE 5. Truth = data/lesson/ledger.jsonl (L0). */
@SpringBootApplication
public class LessonApiApplication {
    public static void main(String[] args) {
        SpringApplication.run(LessonApiApplication.class, args);
    }
}
