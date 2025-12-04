ETL Project – Bitcoin Price Ingestion Pipeline (Python + MySQL)

In acest proiect am facut un pipeline ETL (Extract–Transform–Load) care preia live pretul Bitcoin dintr-un API public, il transforma si il incarca intr-o baza de date MySQL.
Pasii pe care i-am urmat:
1. Extract
Aplic o cerere HTTP catre un API-ul respectiv cu preturi crypto (ex: CoinGecko, Binance) și extrag: timestamp-ul curent si pretul curent al Bitcoin-ului
2. Transform
Se vor pre-procesa datele extrase: conversie de tipuri, validari, formatare pentru baza de date, eliminarea valorilor invalide
3. Load
In aceasta etapa incarc datele in bd-ul meu MySQL. Ma conectez la la baza de date, fac SQL queries, si logging la executie

Tehnologiile pe care le-am utilizat sunt Python 3, MySQL Workbench, Requests de tip http.

Scopul acestui proiect a fost sa dezvolt un pipeline ETL, sa integrez un API extern, sa validez si procesez datele, sa le stochez in BD

Orchestrarea acestui proiect o fac cu Apache Airflow.
