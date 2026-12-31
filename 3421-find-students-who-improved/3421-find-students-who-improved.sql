
WITH ScoreComparison AS (
    SELECT
        student_id,
        subject,

        FIRST_VALUE(score) OVER (
            PARTITION BY student_id, subject
            ORDER BY STR_TO_DATE(exam_date, '%Y-%m-%d')
        ) AS first_score,

        LAST_VALUE(score) OVER (
            PARTITION BY student_id, subject
            ORDER BY STR_TO_DATE(exam_date, '%Y-%m-%d')
            ROWS BETWEEN UNBOUNDED PRECEDING
            AND UNBOUNDED FOLLOWING
        ) AS latest_score,

        COUNT(*) OVER (
            PARTITION BY student_id, subject
        ) AS total_exams

    FROM Scores
)

SELECT DISTINCT
    student_id,
    subject,
    first_score,
    latest_score
FROM ScoreComparison
WHERE total_exams >= 2
  AND latest_score > first_score
ORDER BY student_id, subject;
