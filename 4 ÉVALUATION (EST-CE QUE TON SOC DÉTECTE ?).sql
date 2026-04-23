/* =====================================================
    ÉVALUATION DES DÉTECTIONS
===================================================== */

SELECT
    COUNT(*) AS total_simulated,
    SUM(CASE WHEN attack_score >= 100 THEN 1 ELSE 0 END) AS detected,
    ROUND(
        SUM(CASE WHEN attack_score >= 100 THEN 1 ELSE 0 END)::numeric
        / COUNT(*) * 100, 2
    ) AS detection_rate
FROM v_attack_score;
