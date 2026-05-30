-- SQL DDL for loker_db (loker table)
CREATE TABLE IF NOT EXISTS loker (
    id_loker VARCHAR(100) PRIMARY KEY,
    id_usaha INTEGER,
    tipe_loker VARCHAR(100),
    harga_per_jam NUMERIC(12,2),
    lokasi VARCHAR(255),
    status VARCHAR(50) DEFAULT 'READY',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_loker_lokasi ON loker(lokasi);
CREATE INDEX IF NOT EXISTS idx_loker_status ON loker(status);

INSERT INTO loker (id_loker, id_usaha, tipe_loker, harga_per_jam, lokasi, status)
VALUES
    ('KCM-A01', 1, 'Small', 8000, 'Kuningan City Mall, Jakarta Selatan', 'READY'),
    ('KCM-A02', 1, 'Medium', 12000, 'Kuningan City Mall, Jakarta Selatan', 'READY'),
    ('KCM-A03', 1, 'Large', 18000, 'Kuningan City Mall, Jakarta Selatan', 'READY'),
    ('AMB-B01', 2, 'Small', 7000, 'Mall Ambasador, Jakarta Selatan', 'READY'),
    ('AMB-B02', 2, 'Medium', 11000, 'Mall Ambasador, Jakarta Selatan', 'READY'),
    ('KOKAS-C01', 3, 'Medium', 13000, 'Kota Kasablanka, Jakarta Selatan', 'READY'),
    ('KOKAS-C02', 3, 'Large', 20000, 'Kota Kasablanka, Jakarta Selatan', 'READY'),
    ('JOG-MAL-01', 10, 'Small', 8000, 'Malioboro Mall, Yogyakarta', 'READY'),
    ('JOG-MAL-02', 10, 'Medium', 12000, 'Malioboro Mall, Yogyakarta', 'READY'),
    ('JOG-AMPLAZ-01', 11, 'Small', 7500, 'Plaza Ambarrukmo, Yogyakarta', 'READY'),
    ('JOG-AMPLAZ-02', 11, 'Large', 17000, 'Plaza Ambarrukmo, Yogyakarta', 'READY'),
    ('JOG-HARTONO-01', 12, 'Medium', 11500, 'Hartono Mall Yogyakarta', 'READY'),
    ('JOG-HARTONO-02', 12, 'Large', 18000, 'Hartono Mall Yogyakarta', 'READY'),
    ('JOG-JCM-01', 13, 'Small', 7000, 'Jogja City Mall, Yogyakarta', 'READY'),
    ('JOG-JCM-02', 13, 'Medium', 10500, 'Jogja City Mall, Yogyakarta', 'READY'),
    ('JOG-GALERIA-01', 14, 'Small', 6500, 'Galeria Mall Yogyakarta', 'READY'),
    ('JOG-GALERIA-02', 14, 'Medium', 9500, 'Galeria Mall Yogyakarta', 'READY'),
    ('JOG-TUGU-01', 15, 'Small', 8000, 'Stasiun Tugu Yogyakarta', 'READY'),
    ('JOG-TUGU-02', 15, 'Large', 18000, 'Stasiun Tugu Yogyakarta', 'READY'),
    ('JOG-LEMP-01', 16, 'Small', 6500, 'Stasiun Lempuyangan, Yogyakarta', 'READY'),
    ('JOG-LEMP-02', 16, 'Medium', 9500, 'Stasiun Lempuyangan, Yogyakarta', 'READY'),
    ('JOG-GIWANGAN-01', 17, 'Small', 5000, 'Terminal Giwangan, Yogyakarta', 'READY'),
    ('JOG-GIWANGAN-02', 17, 'Large', 13000, 'Terminal Giwangan, Yogyakarta', 'READY'),
    ('JOG-UGM-01', 18, 'Small', 7000, 'Universitas Gadjah Mada, Yogyakarta', 'READY'),
    ('JOG-UGM-02', 18, 'Medium', 10000, 'Universitas Gadjah Mada, Yogyakarta', 'READY'),
    ('JOG-ADISUTJIPTO-01', 19, 'Medium', 11000, 'Bandara Adisutjipto, Yogyakarta', 'READY'),
    ('JOG-ADISUTJIPTO-02', 19, 'Large', 16000, 'Bandara Adisutjipto, Yogyakarta', 'READY')
ON CONFLICT (id_loker) DO NOTHING;
