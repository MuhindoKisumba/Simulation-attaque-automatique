/* =====================================================
    SCÉNARIOS DE SIMULATION
===================================================== */

CREATE TABLE IF NOT EXISTS attack_scenarios (
    id SERIAL PRIMARY KEY,
    name TEXT,
    description TEXT,
    severity INT,
    enabled BOOLEAN DEFAULT TRUE
);

INSERT INTO attack_scenarios (name, description, severity) VALUES
('BRUTE_FORCE', 'Tentatives SSH multiples', 80),
('DATA_EXFIL', 'Requêtes DB suspectes', 90),
('LATERAL_MOVE', 'Connexion multi-IP', 100)
ON CONFLICT DO NOTHING;
