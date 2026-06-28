CREATE TABLE "user"(
    "id" INTEGER NOT NULL,
    "user_name" VARCHAR(255) NOT NULL,
    "email" VARCHAR(255) NOT NULL,
    "password" VARCHAR(255) NOT NULL,
    "role" VARCHAR(255) CHECK
        ("role" IN('')) NOT NULL,
        "profile_pic" TEXT NOT NULL,
        "date_joined" DATE NOT NULL,
        "is_banned" BOOLEAN NOT NULL
);
ALTER TABLE
    "user" ADD PRIMARY KEY("id");
CREATE TABLE "course"(
    "course_id" BIGINT NOT NULL,
    "title" VARCHAR(255) NOT NULL,
    "description" TEXT NOT NULL,
    "instractor_id" BIGINT NOT NULL,
    "release_date" DATE NOT NULL,
    "is_active" BOOLEAN NOT NULL
);
ALTER TABLE
    "course" ADD PRIMARY KEY("course_id");
CREATE TABLE "enrollment table"(
    "id" BIGINT NOT NULL,
    "course_id" BIGINT NOT NULL,
    "student_id" BIGINT NOT NULL,
    "enrolled_on" DATE NOT NULL
);
ALTER TABLE
    "enrollment table" ADD PRIMARY KEY("id");
CREATE TABLE "assignment_submission"(
    "submission_id" BIGINT NOT NULL,
    "assignment_id" BIGINT NOT NULL,
    "student_id" BIGINT NOT NULL,
    "submission_date" DATE NOT NULL,
    "grade" BIGINT NOT NULL,
    "feedback" TEXT NOT NULL
);
ALTER TABLE
    "assignment_submission" ADD PRIMARY KEY("submission_id");
CREATE TABLE "assignment"(
    "asignment_id" BIGINT NOT NULL,
    "couse_id" BIGINT NOT NULL,
    "title" VARCHAR(255) NOT NULL,
    "description" TEXT NOT NULL,
    "due_date" DATE NOT NULL,
    "max_score" BIGINT NOT NULL
);
ALTER TABLE
    "assignment" ADD PRIMARY KEY("asignment_id");
CREATE TABLE "recommendation"(
    "recommendation_id" BIGINT NOT NULL,
    "student_id" BIGINT NOT NULL,
    "course_id" BIGINT NOT NULL,
    "recommendation_on" DATE NOT NULL
);
ALTER TABLE
    "recommendation" ADD PRIMARY KEY("recommendation_id");
CREATE TABLE "notification"(
    "notification_id" BIGINT NOT NULL,
    "recever_id" BIGINT NOT NULL,
    "message" TEXT NOT NULL,
    "is_read" BOOLEAN NOT NULL,
    "created_at" DATE NOT NULL
);
ALTER TABLE
    "notification" ADD PRIMARY KEY("notification_id");
CREATE TABLE "analytics"(
    "analytics_id" BIGINT NOT NULL,
    "couse_id" BIGINT NOT NULL,
    "metric" VARCHAR(255) NOT NULL,
    "value" DECIMAL(8, 2) NOT NULL,
    "recorded_at" DATE NOT NULL
);
ALTER TABLE
    "analytics" ADD PRIMARY KEY("analytics_id");
CREATE TABLE "message"(
    "message_id" BIGINT NOT NULL,
    "sender_id" BIGINT NOT NULL,
    "recever_id" BIGINT NOT NULL,
    "content" TEXT NOT NULL,
    "sent_at" DATE NOT NULL,
    "is_read" BOOLEAN NOT NULL
);
ALTER TABLE
    "message" ADD PRIMARY KEY("message_id");
CREATE TABLE "badge"(
    "badge_id" BIGINT NOT NULL,
    "student_id" BIGINT NOT NULL,
    "badge_name" VARCHAR(255) NOT NULL,
    "earned_on" DATE NOT NULL,
    "course_id" BIGINT NOT NULL
);
ALTER TABLE
    "badge" ADD PRIMARY KEY("badge_id");
CREATE TABLE "report"(
    "report_id" BIGINT NOT NULL,
    "instractor_id" BIGINT NOT NULL,
    "student_id" BIGINT NOT NULL,
    "reason" TEXT NOT NULL,
    "created _at" DATE NOT NULL
);
ALTER TABLE
    "report" ADD PRIMARY KEY("report_id");
ALTER TABLE
    "report" ADD CONSTRAINT "report_student_id_foreign" FOREIGN KEY("student_id") REFERENCES "user"("id");
ALTER TABLE
    "badge" ADD CONSTRAINT "badge_course_id_foreign" FOREIGN KEY("course_id") REFERENCES "course"("course_id");
ALTER TABLE
    "enrollment table" ADD CONSTRAINT "enrollment table_course_id_foreign" FOREIGN KEY("course_id") REFERENCES "course"("course_id");
ALTER TABLE
    "message" ADD CONSTRAINT "message_sender_id_foreign" FOREIGN KEY("sender_id") REFERENCES "user"("id");
ALTER TABLE
    "notification" ADD CONSTRAINT "notification_recever_id_foreign" FOREIGN KEY("recever_id") REFERENCES "user"("id");
ALTER TABLE
    "recommendation" ADD CONSTRAINT "recommendation_student_id_foreign" FOREIGN KEY("student_id") REFERENCES "user"("id");
ALTER TABLE
    "recommendation" ADD CONSTRAINT "recommendation_course_id_foreign" FOREIGN KEY("course_id") REFERENCES "course"("course_id");
ALTER TABLE
    "enrollment table" ADD CONSTRAINT "enrollment table_student_id_foreign" FOREIGN KEY("student_id") REFERENCES "user"("id");
ALTER TABLE
    "message" ADD CONSTRAINT "message_recever_id_foreign" FOREIGN KEY("recever_id") REFERENCES "user"("id");
ALTER TABLE
    "analytics" ADD CONSTRAINT "analytics_couse_id_foreign" FOREIGN KEY("couse_id") REFERENCES "course"("course_id");
ALTER TABLE
    "course" ADD CONSTRAINT "course_instractor_id_foreign" FOREIGN KEY("instractor_id") REFERENCES "user"("id");
ALTER TABLE
    "assignment_submission" ADD CONSTRAINT "assignment_submission_student_id_foreign" FOREIGN KEY("student_id") REFERENCES "user"("id");
ALTER TABLE
    "badge" ADD CONSTRAINT "badge_student_id_foreign" FOREIGN KEY("student_id") REFERENCES "user"("id");
ALTER TABLE
    "report" ADD CONSTRAINT "report_instractor_id_foreign" FOREIGN KEY("instractor_id") REFERENCES "user"("id");
ALTER TABLE
    "assignment_submission" ADD CONSTRAINT "assignment_submission_assignment_id_foreign" FOREIGN KEY("assignment_id") REFERENCES "assignment"("asignment_id");
ALTER TABLE
    "assignment" ADD CONSTRAINT "assignment_couse_id_foreign" FOREIGN KEY("couse_id") REFERENCES "course"("course_id");