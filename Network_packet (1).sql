CREATE DATABASE network14_db;
use network14_db;
CREATE TABLE network_data (
timestamp DATETIME,
src_ip VARCHAR(50),
dst_ip VARCHAR(50),
src_port INT,
dst_port INT,
protocol VARCHAR(10),
packet_count INT,
total_bytes BIGINT,
duration_seconds FLOAT,
bytes_per_second FLOAT
);
LOAD DATA INFILE 'C:\Users\ashig\OneDrive\Documents\Network_Packet_logs.csv'
INTO TABLE network_data
FIELDS TERMINATED BY ','
IGNORE 1 ROWS;
describe network14_db;
