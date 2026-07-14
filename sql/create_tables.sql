-- ============================================================
-- ETL Pipeline Portfolio Project
-- SQL Server — Table Creation Scripts
-- ============================================================

-- ── STAGING TABLES ──────────────────────────────────────────

CREATE TABLE dbo.article (
    Id_article        INT IDENTITY(1,1) PRIMARY KEY,
    Code_article      NVARCHAR(30),
    Designation       NVARCHAR(150),
    Famille_article   NVARCHAR(80),
    Marque            NVARCHAR(80),
    Fournisseur       NVARCHAR(100),
    Code_Fournisseur  NVARCHAR(20),
    Date_OP_debut     DATE,
    Date_OP_fin       DATE,
    Prix_unitaire     DECIMAL(12,2),
    Reference_Produit NVARCHAR(30),
    Employe_Responsable NVARCHAR(100),
    Email_Employe     NVARCHAR(100),
    date_chargement   DATETIME DEFAULT GETDATE()
);

CREATE TABLE dbo.commande (
    Id_Commande_PK    INT IDENTITY(1,1) PRIMARY KEY,
    Id_Commande       NVARCHAR(20),
    Code_article      NVARCHAR(30),
    Reference_Produit NVARCHAR(30),
    Designation       NVARCHAR(150),
    Famille_article   NVARCHAR(80),
    Marque            NVARCHAR(80),
    Fournisseur       NVARCHAR(100),
    Code_Fournisseur  NVARCHAR(20),
    Quantite_Commandee INT,
    Prix_unitaire     DECIMAL(12,2),
    Chiffre_Affaires  DECIMAL(15,2),
    Date_Commande     DATE,
    Date_Expedition   DATE,
    Delai_Expedition_Jours INT,
    Statut            NVARCHAR(30),
    Type_Commande     NVARCHAR(10),
    Email_Client      NVARCHAR(100),
    Nom_Client        NVARCHAR(150),
    Ville             NVARCHAR(80),
    Code_Postal       NVARCHAR(10),
    Pays              NVARCHAR(50),
    Code_Territoire   NVARCHAR(10),
    Transporteur      NVARCHAR(100),
    Utilisation_Commande NVARCHAR(20),
    Employe_Responsable NVARCHAR(100),
    Email_Employe     NVARCHAR(100),
    Recepteur         NVARCHAR(100),
    Email_Recepteur   NVARCHAR(100),
    date_chargement   DATETIME DEFAULT GETDATE()
);

CREATE TABLE dbo.STC_Out (
    Id_STC            INT IDENTITY(1,1) PRIMARY KEY,
    Id_Commande       NVARCHAR(20),
    Code_article      NVARCHAR(30),
    Statut            NVARCHAR(30),
    Date_Commande     DATE,
    Date_Expedition   DATE,
    Transporteur      NVARCHAR(100),
    Nom_Client        NVARCHAR(150),
    Ville             NVARCHAR(80),
    date_chargement   DATETIME DEFAULT GETDATE()
);

CREATE TABLE dbo.STG_MSC_110 (
    Id_MSC            INT IDENTITY(1,1) PRIMARY KEY,
    Code_Article      NVARCHAR(10),
    Designation       NVARCHAR(30),
    Quantite_Mvt      INT,
    Unite             NVARCHAR(5),
    Date              DATE,
    Code_Depot_Physique NVARCHAR(6),
    Sens_MVT          CHAR(1),
    date_chargement   DATETIME DEFAULT GETDATE()
);

CREATE TABLE dbo.STG_MSC_112 (
    Id_MSC            INT IDENTITY(1,1) PRIMARY KEY,
    Code_Depot_Physique NVARCHAR(6),
    Date              DATE,
    Code_Article      NVARCHAR(10),
    Sens_MVT          CHAR(1),
    Quantite_Mvt      INT,
    Unite             NVARCHAR(5),
    Designation       NVARCHAR(30),
    date_chargement   DATETIME DEFAULT GETDATE()
);

CREATE TABLE dbo.Out_Mouvements_Stock (
    Id_Mvt            INT IDENTITY(1,1) PRIMARY KEY,
    Code_Article      NVARCHAR(10),
    Designation       NVARCHAR(30),
    Quantite_Mvt      INT,
    Unite             NVARCHAR(5),
    Date              DATE,
    Code_Depot_Physique NVARCHAR(6),
    Sens_MVT          CHAR(1),
    date_chargement   DATETIME DEFAULT GETDATE()
);

-- ── DIMENSION TABLES ────────────────────────────────────────

CREATE TABLE dbo.Dim_Client (
    Id_Client         INT IDENTITY(1,1) PRIMARY KEY,
    Email_Client      NVARCHAR(100),
    Nom_Client        NVARCHAR(150),
    date_chargement   DATETIME DEFAULT GETDATE()
);

CREATE TABLE dbo.Dim_commande (
    Id_Dim_Commande   INT IDENTITY(1,1) PRIMARY KEY,
    Id_Commande       NVARCHAR(20),
    Statut            NVARCHAR(30),
    Type_Commande     NVARCHAR(10),
    Utilisation_Commande NVARCHAR(20),
    date_chargement   DATETIME DEFAULT GETDATE()
);

CREATE TABLE dbo.DIM_DATE (
    ID_DATE           INT PRIMARY KEY,
    DATE_COMPLETE     DATE NOT NULL,
    ANNEE             INT,
    MOIS              INT,
    NOM_MOIS          NVARCHAR(20),
    JOUR              INT,
    SEMAINE           INT,
    NOM_JOUR          NVARCHAR(20),
    EST_WEEKEND       BIT
);

CREATE TABLE dbo.Dim_localisation (
    Id_Localisation   INT IDENTITY(1,1) PRIMARY KEY,
    Ville             NVARCHAR(80),
    Code_Postal       NVARCHAR(10),
    Pays              NVARCHAR(50),
    Code_Territoire   NVARCHAR(10),
    date_chargement   DATETIME DEFAULT GETDATE()
);

CREATE TABLE dbo.Dim_produit_commande (
    Id_Produit_Cmd    INT IDENTITY(1,1) PRIMARY KEY,
    Reference_Produit NVARCHAR(30),
    Designation       NVARCHAR(150),
    Famille_article   NVARCHAR(80),
    Marque            NVARCHAR(80),
    date_chargement   DATETIME DEFAULT GETDATE()
);

CREATE TABLE dbo.Dim_recepteur (
    Id_Recepteur      INT IDENTITY(1,1) PRIMARY KEY,
    Recepteur         NVARCHAR(100),
    Email_Recepteur   NVARCHAR(100),
    date_chargement   DATETIME DEFAULT GETDATE()
);

CREATE TABLE dbo.Dim_employe (
    Id_Employe        INT IDENTITY(1,1) PRIMARY KEY,
    Employe_Responsable NVARCHAR(100),
    Email_Employe     NVARCHAR(100),
    date_chargement   DATETIME DEFAULT GETDATE()
);

CREATE TABLE dbo.Dim_fournisseur (
    Id_Fournisseur    INT IDENTITY(1,1) PRIMARY KEY,
    Fournisseur       NVARCHAR(100),
    Code_Fournisseur  NVARCHAR(20),
    date_chargement   DATETIME DEFAULT GETDATE()
);

CREATE TABLE dbo.Dim_produit (
    Id_Produit        INT IDENTITY(1,1) PRIMARY KEY,
    Code_article      NVARCHAR(30),
    Designation       NVARCHAR(150),
    Famille_article   NVARCHAR(80),
    Marque            NVARCHAR(80),
    Prix_unitaire     DECIMAL(12,2),
    date_chargement   DATETIME DEFAULT GETDATE()
);

CREATE TABLE dbo.Dim_expedition (
    Id_Expedition     INT IDENTITY(1,1) PRIMARY KEY,
    Id_Commande       NVARCHAR(20),
    Transporteur      NVARCHAR(100),
    Date_Expedition   DATE,
    Statut            NVARCHAR(30),
    date_chargement   DATETIME DEFAULT GETDATE()
);

CREATE TABLE dbo.Dim_mvt_stock (
    Id_mvt            INT IDENTITY(1,1) PRIMARY KEY,
    Code_Article      NVARCHAR(10),
    Code_Depot_Physique NVARCHAR(6),
    Sens_MVT          CHAR(1),
    Quantite_Mvt      INT,
    Date              DATE,
    date_chargement   DATETIME DEFAULT GETDATE()
);

-- ── FACT TABLES ─────────────────────────────────────────────

CREATE TABLE dbo.Fact_Vente (
    Id_Fait_Vente     INT IDENTITY(1,1) PRIMARY KEY,
    Id_Produit        INT,
    Id_Fournisseur    INT,
    Id_Employe        INT,
    Id_mvt            INT,
    Quantite_Commandee INT,
    Prix_Unitaire     DECIMAL(12,2),
    Chiffre_Affaires  DECIMAL(15,2),
    Marque_Produit    NVARCHAR(80),
    Famille_Produit   NVARCHAR(80),
    date_chargement   DATETIME DEFAULT GETDATE()
);

CREATE TABLE dbo.Fact_Suivi_Commande (
    Id_Fait_Cmd       INT IDENTITY(1,1) PRIMARY KEY,
    Id_Client         INT,
    ID_DATE           INT,
    Id_Localisation   INT,
    Id_Produit_Cmd    INT,
    Id_Dim_Commande   INT,
    Quantite_Commandee INT,
    Delai_Expedition_Jours INT,
    Statut            NVARCHAR(30),
    Transporteur      NVARCHAR(100),
    date_chargement   DATETIME DEFAULT GETDATE()
);

CREATE TABLE dbo.Fact_Suivi_Dispo_Produit (
    Id_Fait_Dispo     INT IDENTITY(1,1) PRIMARY KEY,
    Id_mvt            INT,
    Id_Produit        INT,
    Id_Fournisseur    INT,
    ID_DATE           INT,
    Quantite_Mvt      INT,
    Sens_MVT          CHAR(1),
    Code_Depot        NVARCHAR(6),
    date_chargement   DATETIME DEFAULT GETDATE()
);
