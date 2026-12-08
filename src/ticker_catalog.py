"""Simboli Yahoo Finance da copiare in DEFAULT_TICKERS in main.py."""

INDICI = (
    # Stati Uniti
    "^GSPC",  # S&P 500
    "^NDX",  # Nasdaq-100
    "^IXIC",  # Nasdaq Composite
    "^DJI",  # Dow Jones Industrial Average
    "^RUT",  # Russell 2000

    # Europa
    "^STOXX50E",  # EURO STOXX 50
    "^FTSE",  # FTSE 100, Regno Unito
    "^GDAXI",  # DAX, Germania
    "^FCHI",  # CAC 40, Francia
    "FTSEMIB.MI",  # FTSE MIB, Italia
    "^IBEX",  # IBEX 35, Spagna

    # Asia e Pacifico
    "^N225",  # Nikkei 225, Giappone
    "^HSI",  # Hang Seng, Hong Kong
    "000001.SS",  # Shanghai Composite, Cina
    "^NSEI",  # Nifty 50, India
    "^KS11",  # KOSPI, Corea del Sud
    "^TWII",  # TAIEX, Taiwan
    "^AXJO",  # S&P/ASX 200, Australia

    # Canada e Brasile
    "^GSPTSE",  # S&P/TSX Composite, Canada
    "^BVSP",  # Ibovespa, Brasile
)

# Quotazioni su ETFplus (Milano). Gli ISIN nei commenti servono per la ricerca sui broker.
# Acc = accumulazione, Dist = distribuzione.
ETF_AZIONARI_UCITS = (
    # Globali e mercati emergenti
    "VWCE.MI",  # Vanguard FTSE All-World, Acc (ISIN IE00BK5BQT80)
    "VWRL.MI",  # Vanguard FTSE All-World, Dist (ISIN IE00B3RBWM25)
    "SWDA.MI",  # iShares Core MSCI World (mercati sviluppati), Acc (ISIN IE00B4L5Y983)
    "EIMI.MI",  # iShares Core MSCI Emerging Markets IMI, Acc (ISIN IE00BKM4GZ66)

    # Stati Uniti
    "VUAA.MI",  # Vanguard S&P 500, Acc (ISIN IE00BFMXXD54)
    "VUSA.MI",  # Vanguard S&P 500, Dist (ISIN IE00B3XXRP09)
    "EQQQ.MI",  # Invesco EQQQ Nasdaq-100, Dist (ISIN IE0032077012)

    # Europa e Asia
    "EXSA.MI",  # iShares STOXX Europe 600, Dist (ISIN DE0002635307)
    "IMEU.MI",  # iShares Core MSCI Europe, Dist (ISIN IE00B1YZSC51)
    "CSMIB.MI",  # iShares FTSE MIB, Acc (ISIN IE00B53L4X51)
    "SJPA.MI",  # iShares Core MSCI Japan IMI, Acc (ISIN IE00B4L5YX21)
    "NDIA.MI",  # iShares MSCI India, Acc (ISIN IE00BZCQB185)
)

# Prima pagina dello screener ETF di Yahoo Finance (Nasdaq GM, 8 dicembre 2026).
# Le quotazioni di questo gruppo sono in USD. Gli ISIN sono nei commenti.
ETF_USA_YAHOO = (
    "VXUS",  # Vanguard Total International Stock (ISIN US9219097683)
    "QQQ",  # Invesco QQQ Trust (Nasdaq-100) (ISIN US46090E1038)
    "BND",  # Vanguard Total Bond Market (ISIN US9219378356)
    "BNDX",  # Vanguard Total International Bond (ISIN US92203J4076)
    "QQQM",  # Invesco Nasdaq-100 (ISIN US46138G6492)
    "VTIP",  # Vanguard Short-Term Inflation-Protected Securities (ISIN US9220208055)
    "VCIT",  # Vanguard Intermediate-Term Corporate Bond (ISIN US92206C8709)
    "SMH",  # VanEck Semiconductor (ISIN US92189F6768)
    "IXUS",  # iShares Core MSCI Total International Stock (ISIN US46432F8344)
    "VCSH",  # Vanguard Short-Term Corporate Bond (ISIN US92206C4096)
    "VGIT",  # Vanguard Intermediate-Term Treasury (ISIN US92206C7065)
    "VONG",  # Vanguard Russell 1000 Growth (ISIN US92206C6802)
    "IUSB",  # iShares Core Universal USD Bond (ISIN US46434V6130)
    "TLT",  # iShares 20+ Year Treasury Bond (ISIN US4642874329)
    "IEF",  # iShares 7–10 Year Treasury Bond (ISIN US4642874402)
    "IBIT",  # iShares Bitcoin Trust (ISIN US46438F1012)
    "JEPQ",  # JPMorgan Nasdaq Equity Premium Income (ISIN US46654Q2030)
    "VGSH",  # Vanguard Short-Term Treasury (ISIN US92206C1027)
    "SOXX",  # iShares Semiconductor (ISIN US4642875235)
    "MBB",  # iShares MBS (ISIN US4642885887)
    "ACWI",  # iShares MSCI ACWI (ISIN US4642882579)
    "IUSG",  # iShares Core S&P U.S. Growth (ISIN US4642876712)
    "TQQQ",  # ProShares UltraPro QQQ (leva 3x giornaliera) (ISIN US74347X8314)
    "IUSV",  # iShares Core S&P U.S. Value (ISIN US4642876639)
    "SHY",  # iShares 1–3 Year Treasury Bond (ISIN US4642874576)
)

# Benchmark di rendimento su Yahoo Finance.
RENDIMENTI_TREASURY = (
    "^IRX",  # USA, Treasury bill a 13 settimane
    "^FVX",  # USA, Treasury a 5 anni
    "^TNX",  # USA, Treasury a 10 anni
    "^TYX",  # USA, Treasury a 30 anni
)

# Prezzi dei futures su Yahoo Finance.
FUTURES_TREASURY = (
    "ZT=F",  # USA, 2-Year T-Note
    "ZF=F",  # USA, 5-Year T-Note
    "ZN=F",  # USA, 10-Year T-Note
    "ZB=F",  # USA, T-Bond
    "UB=F",  # USA, Ultra T-Bond (titoli consegnabili con almeno 25 anni residui)
)

COMMODITIES = (
    # Energia
    "CL=F",  # Petrolio WTI
    "BZ=F",  # Petrolio Brent
    "NG=F",  # Gas naturale Henry Hub
    "RB=F",  # Benzina RBOB
    "HO=F",  # Gasolio da riscaldamento / ULSD

    # Metalli
    "GC=F",  # Oro
    "SI=F",  # Argento
    "HG=F",  # Rame
    "PL=F",  # Platino
    "PA=F",  # Palladio

    # Cereali e semi oleosi
    "ZC=F",  # Mais
    "ZW=F",  # Grano tenero di Chicago
    "ZS=F",  # Soia
    "ZM=F",  # Farina di soia
    "ZL=F",  # Olio di soia
    "ZO=F",  # Avena

    # Altri agricoli e bestiame
    "KC=F",  # Caffè arabica
    "CC=F",  # Cacao
    "SB=F",  # Zucchero n. 11
    "CT=F",  # Cotone
    "OJ=F",  # Succo d'arancia
    "LE=F",  # Bovini vivi
    "HE=F",  # Suini magri
)

# Composizione del 7 dicembre 2026: https://moneydesks.com/nasdaq-100
NASDAQ_100 = (
    "AAPL",  # Apple Inc.
    "ABNB",  # Airbnb
    "ADBE",  # Adobe Inc.
    "ADI",  # Analog Devices
    "ADP",  # Automatic Data Processing
    "ADSK",  # Autodesk
    "AEP",  # American Electric Power
    "ALAB",  # Astera Labs
    "ALNY",  # Alnylam Pharmaceuticals
    "AMAT",  # Applied Materials
    "AMD",  # Advanced Micro Devices
    "AMGN",  # Amgen
    "AMZN",  # Amazon
    "APP",  # AppLovin
    "ARM",  # Arm Holdings
    "ASML",  # ASML Holding
    "AVGO",  # Broadcom
    "AXON",  # Axon Enterprise
    "BKNG",  # Booking Holdings
    "BKR",  # Baker Hughes
    "CCEP",  # Coca-Cola Europacific Partners
    "CDNS",  # Cadence Design Systems
    "CEG",  # Constellation Energy
    "CMCSA",  # Comcast
    "COST",  # Costco
    "CPRT",  # Copart
    "CRWD",  # CrowdStrike
    "CRWV",  # CoreWeave
    "CSCO",  # Cisco
    "CSX",  # CSX Corporation
    "CTAS",  # Cintas
    "DASH",  # DoorDash
    "DDOG",  # Datadog
    "DXCM",  # DexCom
    "EXC",  # Exelon
    "FANG",  # Diamondback Energy
    "FAST",  # Fastenal
    "FER",  # Ferrovial
    "FTNT",  # Fortinet
    "GEHC",  # GE HealthCare
    "GILD",  # Gilead Sciences
    "GOOG",  # Alphabet Inc. (Class C)
    "GOOGL",  # Alphabet Inc. (Class A)
    "HON",  # Honeywell Technologies
    "HONA",  # Honeywell Aerospace
    "IDXX",  # Idexx Laboratories
    "INTC",  # Intel
    "INTU",  # Intuit
    "ISRG",  # Intuitive Surgical
    "KDP",  # Keurig Dr Pepper
    "KLAC",  # KLA Corporation
    "LIN",  # Linde plc
    "LITE",  # Lumentum
    "LRCX",  # Lam Research
    "MAR",  # Marriott International
    "MCHP",  # Microchip Technology
    "MDLZ",  # Mondelez International
    "MELI",  # Mercado Libre
    "META",  # Meta Platforms
    "MNST",  # Monster Beverage
    "MPWR",  # Monolithic Power Systems
    "MRNA",  # Moderna
    "MRVL",  # Marvell Technology
    "MSFT",  # Microsoft
    "MSTR",  # MicroStrategy
    "MU",  # Micron Technology
    "NBIS",  # Nebius Group
    "NFLX",  # Netflix, Inc.
    "NVDA",  # Nvidia
    "NXPI",  # NXP Semiconductors
    "ODFL",  # Old Dominion Freight Line
    "ORLY",  # O'Reilly Automotive
    "PANW",  # Palo Alto Networks
    "PAYX",  # Paychex
    "PCAR",  # Paccar
    "PDD",  # PDD Holdings
    "PEP",  # PepsiCo
    "PLTR",  # Palantir Technologies
    "PYPL",  # PayPal
    "QCOM",  # Qualcomm
    "REGN",  # Regeneron Pharmaceuticals
    "RKLB",  # Rocket Lab
    "ROP",  # Roper Technologies
    "ROST",  # Ross Stores
    "SBUX",  # Starbucks
    "SHOP",  # Shopify
    "SNDK",  # Sandisk
    "SNPS",  # Synopsys
    "SPCX",  # SpaceX
    "STX",  # Seagate Technology
    "TER",  # Teradyne
    "TMUS",  # T-Mobile US
    "TRI",  # Thomson Reuters
    "TSLA",  # Tesla, Inc.
    "TTWO",  # Take-Two Interactive
    "TXN",  # Texas Instruments
    "VRTX",  # Vertex Pharmaceuticals
    "WDAY",  # Workday, Inc.
    "WDC",  # Western Digital
    "WMT",  # Walmart
    "XEL",  # Xcel Energy
)

# Composizione del 7 dicembre 2026: https://flashfinanceusa.com/index/sp-500/companies/
SP_500 = (
    "A",  # Agilent Technologies
    "AAPL",  # Apple Inc.
    "ABBV",  # AbbVie
    "ABNB",  # Airbnb
    "ABT",  # Abbott Laboratories
    "ACGL",  # Arch Capital Group
    "ACN",  # Accenture
    "ADBE",  # Adobe Inc.
    "ADI",  # Analog Devices
    "ADM",  # Archer Daniels Midland
    "ADP",  # Automatic Data Processing
    "ADSK",  # Autodesk
    "AEE",  # Ameren
    "AEP",  # American Electric Power
    "AFL",  # Aflac
    "AIG",  # American International Group
    "AIZ",  # Assurant
    "AJG",  # Arthur J. Gallagher & Co.
    "AKAM",  # Akamai Technologies
    "ALB",  # Albemarle Corporation
    "ALGN",  # Align Technology
    "ALL",  # Allstate
    "ALLE",  # Allegion
    "AMAT",  # Applied Materials
    "AMCR",  # Amcor
    "AMD",  # Advanced Micro Devices
    "AME",  # Ametek
    "AMGN",  # Amgen
    "AMP",  # Ameriprise Financial
    "AMT",  # American Tower
    "AMZN",  # Amazon
    "ANET",  # Arista Networks
    "AON",  # Aon plc
    "AOS",  # A. O. Smith
    "APA",  # APA Corporation
    "APD",  # Air Products
    "APH",  # Amphenol
    "APO",  # Apollo Global Management
    "APP",  # AppLovin
    "APTV",  # Aptiv
    "ARE",  # Alexandria Real Estate Equities
    "ARES",  # Ares Management
    "ATO",  # Atmos Energy
    "AVGO",  # Broadcom
    "AVY",  # Avery Dennison
    "AWK",  # American Water Works
    "AXON",  # Axon Enterprise
    "AXP",  # American Express
    "AZO",  # AutoZone
    "BA",  # Boeing
    "BAC",  # Bank of America
    "BALL",  # Ball Corporation
    "BAX",  # Baxter International
    "BBY",  # Best Buy
    "BDX",  # Becton Dickinson
    "BE",  # Bloom Energy
    "BEN",  # Franklin Resources
    "BF-B",  # Brown–Forman
    "BG",  # Bunge Global
    "BIIB",  # Biogen
    "BKNG",  # Booking Holdings
    "BKR",  # Baker Hughes
    "BLK",  # BlackRock
    "BMY",  # Bristol Myers Squibb
    "BNY",  # BNY Mellon
    "BR",  # Broadridge Financial Solutions
    "BRK-B",  # Berkshire Hathaway
    "BRO",  # Brown & Brown
    "BSX",  # Boston Scientific
    "BX",  # Blackstone Inc.
    "BXP",  # BXP, Inc.
    "C",  # Citigroup
    "CAH",  # Cardinal Health
    "CARR",  # Carrier Global
    "CASY",  # Casey's
    "CAT",  # Caterpillar Inc.
    "CB",  # Chubb Limited
    "CBOE",  # Cboe Global Markets
    "CBRE",  # CBRE Group
    "CCI",  # Crown Castle
    "CCL",  # Carnival Corporation
    "CDNS",  # Cadence Design Systems
    "CDW",  # CDW Corporation
    "CEG",  # Constellation Energy
    "CF",  # CF Industries
    "CFG",  # Citizens Financial Group
    "CHD",  # Church & Dwight
    "CHRW",  # C.H. Robinson
    "CHTR",  # Charter Communications
    "CI",  # Cigna
    "CIEN",  # Ciena
    "CINF",  # Cincinnati Financial
    "CL",  # Colgate-Palmolive
    "CLX",  # Clorox
    "CMCSA",  # Comcast
    "CME",  # CME Group
    "CMG",  # Chipotle Mexican Grill
    "CMI",  # Cummins
    "CMS",  # CMS Energy
    "CNC",  # Centene Corporation
    "CNP",  # CenterPoint Energy
    "COF",  # Capital One
    "COHR",  # Coherent Corp.
    "COIN",  # Coinbase
    "COO",  # Cooper Companies (The)
    "COP",  # ConocoPhillips
    "COR",  # Cencora
    "COST",  # Costco
    "CPAY",  # Corpay
    "CPRT",  # Copart
    "CPT",  # Camden Property Trust
    "CRH",  # CRH plc
    "CRL",  # Charles River Laboratories
    "CRM",  # Salesforce
    "CRWD",  # CrowdStrike
    "CSCO",  # Cisco
    "CSGP",  # CoStar Group
    "CSX",  # CSX Corporation
    "CTAS",  # Cintas
    "CTSH",  # Cognizant
    "CVNA",  # Carvana
    "CVS",  # CVS Health
    "CVX",  # Chevron Corporation
    "D",  # Dominion Energy
    "DAL",  # Delta Air Lines
    "DASH",  # DoorDash
    "DD",  # DuPont
    "DDOG",  # Datadog
    "DE",  # Deere & Company
    "DECK",  # Deckers Brands
    "DELL",  # Dell Technologies
    "DG",  # Dollar General
    "DGX",  # Quest Diagnostics
    "DHI",  # D. R. Horton
    "DHR",  # Danaher Corporation
    "DIS",  # Walt Disney Company (The)
    "DLR",  # Digital Realty
    "DLTR",  # Dollar Tree
    "DOC",  # Healthpeak Properties
    "DOV",  # Dover Corporation
    "DOW",  # Dow Inc.
    "DPZ",  # Domino's
    "DRI",  # Darden Restaurants
    "DTE",  # DTE Energy
    "DUK",  # Duke Energy
    "DVA",  # DaVita
    "DVN",  # Devon Energy
    "DXCM",  # Dexcom
    "EBAY",  # eBay Inc.
    "ECHO",  # EchoStar
    "ECL",  # Ecolab
    "ED",  # Consolidated Edison
    "EFX",  # Equifax
    "EG",  # Everest Group
    "EIX",  # Edison International
    "EL",  # Estée Lauder Companies (The)
    "ELV",  # Elevance Health
    "EME",  # Emcor
    "EMR",  # Emerson Electric
    "EOG",  # EOG Resources
    "EQIX",  # Equinix
    "EQT",  # EQT Corporation
    "ERIE",  # Erie Indemnity
    "ES",  # Eversource Energy
    "ESS",  # Essex Property Trust
    "ETN",  # Eaton Corporation
    "ETR",  # Entergy
    "EVRG",  # Evergy
    "EW",  # Edwards Lifesciences
    "EXC",  # Exelon
    "EXE",  # Expand Energy
    "EXPD",  # Expeditors International
    "EXPE",  # Expedia Group
    "EXR",  # Extra Space Storage
    "F",  # Ford Motor Company
    "FANG",  # Diamondback Energy
    "FAST",  # Fastenal
    "FCX",  # Freeport-McMoRan
    "FDS",  # FactSet
    "FDX",  # FedEx
    "FDXF",  # FedEx Freight
    "FE",  # FirstEnergy
    "FERG",  # Ferguson Enterprises
    "FFIV",  # F5, Inc.
    "FICO",  # Fair Isaac
    "FIS",  # Fidelity National Information Services
    "FISV",  # Fiserv
    "FITB",  # Fifth Third Bancorp
    "FIX",  # Comfort Systems USA
    "FLEX",  # Flex Ltd.
    "FOX",  # Fox Corporation (Class B)
    "FOXA",  # Fox Corporation (Class A)
    "FRT",  # Federal Realty Investment Trust
    "FSLR",  # First Solar
    "FTNT",  # Fortinet
    "FTV",  # Fortive
    "GD",  # General Dynamics
    "GDDY",  # GoDaddy
    "GE",  # GE Aerospace
    "GEHC",  # GE HealthCare
    "GEN",  # Gen Digital
    "GEV",  # GE Vernova
    "GILD",  # Gilead Sciences
    "GIS",  # General Mills
    "GL",  # Globe Life
    "GLW",  # Corning Inc.
    "GM",  # General Motors
    "GNRC",  # Generac
    "GOOG",  # Alphabet Inc. (Class C)
    "GOOGL",  # Alphabet Inc. (Class A)
    "GPC",  # Genuine Parts Company
    "GPN",  # Global Payments
    "GRMN",  # Garmin
    "GS",  # Goldman Sachs
    "GWW",  # W. W. Grainger
    "HAL",  # Halliburton
    "HAS",  # Hasbro
    "HBAN",  # Huntington Bancshares
    "HCA",  # HCA Healthcare
    "HD",  # Home Depot (The)
    "HIG",  # Hartford (The)
    "HII",  # Huntington Ingalls Industries
    "HLT",  # Hilton Worldwide
    "HON",  # Honeywell Technologies
    "HONA",  # Honeywell Aerospace
    "HOOD",  # Robinhood Markets
    "HPE",  # Hewlett Packard Enterprise
    "HPQ",  # HP Inc.
    "HRL",  # Hormel Foods
    "HSIC",  # Henry Schein
    "HST",  # Host Hotels & Resorts
    "HSY",  # Hershey Company (The)
    "HUBB",  # Hubbell Incorporated
    "HUM",  # Humana
    "HWM",  # Howmet Aerospace
    "IBKR",  # Interactive Brokers
    "IBM",  # IBM
    "ICE",  # Intercontinental Exchange
    "IDXX",  # Idexx Laboratories
    "IEX",  # IDEX Corporation
    "IFF",  # International Flavors & Fragrances
    "ILMN",  # Illumina, Inc.
    "INCY",  # Incyte
    "INTC",  # Intel
    "INTU",  # Intuit
    "INVH",  # Invitation Homes
    "IP",  # International Paper
    "IQV",  # IQVIA
    "IR",  # Ingersoll Rand
    "IRM",  # Iron Mountain
    "ISRG",  # Intuitive Surgical
    "IT",  # Gartner
    "ITW",  # Illinois Tool Works
    "IVZ",  # Invesco
    "J",  # Jacobs Solutions
    "JBHT",  # J.B. Hunt
    "JBL",  # Jabil
    "JCI",  # Johnson Controls
    "JKHY",  # Jack Henry & Associates
    "JNJ",  # Johnson & Johnson
    "JPM",  # JPMorgan Chase
    "KDP",  # Keurig Dr Pepper
    "KEY",  # KeyCorp
    "KEYS",  # Keysight Technologies
    "KHC",  # Kraft Heinz
    "KIM",  # Kimco Realty
    "KKR",  # KKR & Co.
    "KLAC",  # KLA Corporation
    "KMB",  # Kimberly-Clark
    "KMI",  # Kinder Morgan
    "KO",  # Coca-Cola Company (The)
    "KR",  # Kroger
    "L",  # Loews Corporation
    "LDOS",  # Leidos
    "LEN",  # Lennar
    "LH",  # Labcorp
    "LHX",  # L3Harris
    "LII",  # Lennox International
    "LIN",  # Linde plc
    "LITE",  # Lumentum
    "LLY",  # Lilly (Eli)
    "LMT",  # Lockheed Martin
    "LNT",  # Alliant Energy
    "LOW",  # Lowe's
    "LRCX",  # Lam Research
    "LULU",  # Lululemon Athletica
    "LUV",  # Southwest Airlines
    "LVS",  # Las Vegas Sands
    "LYB",  # LyondellBasell
    "LYV",  # Live Nation Entertainment
    "MA",  # Mastercard
    "MAA",  # Mid-America Apartment Communities
    "MAR",  # Marriott International
    "MAS",  # Masco
    "MCD",  # McDonald's
    "MCHP",  # Microchip Technology
    "MCK",  # McKesson
    "MCO",  # Moody's Corporation
    "MDLZ",  # Mondelez International
    "MDT",  # Medtronic
    "MET",  # MetLife
    "META",  # Meta Platforms
    "MGM",  # MGM Resorts
    "MKC",  # McCormick & Company
    "MLM",  # Martin Marietta Materials
    "MMM",  # 3M
    "MNST",  # Monster Beverage
    "MO",  # Altria
    "MOS",  # Mosaic Company (The)
    "MPC",  # Marathon Petroleum
    "MPWR",  # Monolithic Power Systems
    "MRK",  # Merck & Co.
    "MRNA",  # Moderna
    "MRSH",  # Marsh McLennan
    "MRVL",  # Marvell Technology
    "MS",  # Morgan Stanley
    "MSCI",  # MSCI
    "MSFT",  # Microsoft
    "MSI",  # Motorola Solutions
    "MTB",  # M&T Bank
    "MTD",  # Mettler Toledo
    "MU",  # Micron Technology
    "NCLH",  # Norwegian Cruise Line Holdings
    "NDAQ",  # Nasdaq, Inc.
    "NDSN",  # Nordson Corporation
    "NEE",  # NextEra Energy
    "NEM",  # Newmont
    "NFLX",  # Netflix
    "NI",  # NiSource
    "NKE",  # Nike, Inc.
    "NOC",  # Northrop Grumman
    "NOW",  # ServiceNow
    "NRG",  # NRG Energy
    "NSC",  # Norfolk Southern
    "NTAP",  # NetApp
    "NTRS",  # Northern Trust
    "NUE",  # Nucor
    "NVDA",  # Nvidia
    "NVR",  # NVR, Inc.
    "NWS",  # News Corp (Class B)
    "NWSA",  # News Corp (Class A)
    "NXPI",  # NXP Semiconductors
    "O",  # Realty Income
    "ODFL",  # Old Dominion
    "OKE",  # Oneok
    "OKTA",  # Okta, Inc.
    "OMC",  # Omnicom Group
    "ON",  # ON Semiconductor
    "ORCL",  # Oracle Corporation
    "ORLY",  # O'Reilly Automotive
    "OTIS",  # Otis Worldwide
    "OXY",  # Occidental Petroleum
    "P",  # Everpure
    "PANW",  # Palo Alto Networks
    "PAYX",  # Paychex
    "PCAR",  # Paccar
    "PCG",  # PG&E Corporation
    "PEG",  # Public Service Enterprise Group
    "PEP",  # PepsiCo
    "PFE",  # Pfizer
    "PFG",  # Principal Financial Group
    "PG",  # Procter & Gamble
    "PGR",  # Progressive Corporation
    "PH",  # Parker Hannifin
    "PHM",  # PulteGroup
    "PKG",  # Packaging Corporation of America
    "PLD",  # Prologis
    "PLTR",  # Palantir Technologies
    "PM",  # Philip Morris International
    "PNC",  # PNC Financial Services
    "PNR",  # Pentair
    "PNW",  # Pinnacle West Capital
    "PODD",  # Insulet Corporation
    "PPG",  # PPG Industries
    "PPL",  # PPL Corporation
    "PRU",  # Prudential Financial
    "PSA",  # Public Storage
    "PSX",  # Phillips 66
    "PTC",  # PTC Inc.
    "PWR",  # Quanta Services
    "PYPL",  # PayPal
    "Q",  # Qnity Electronics
    "QCOM",  # Qualcomm
    "RCL",  # Royal Caribbean Group
    "RDDT",  # Reddit
    "REG",  # Regency Centers
    "REGN",  # Regeneron Pharmaceuticals
    "RF",  # Regions Financial Corporation
    "RJF",  # Raymond James Financial
    "RKT",  # Rocket Companies
    "RL",  # Ralph Lauren Corporation
    "RMD",  # ResMed
    "ROK",  # Rockwell Automation
    "ROL",  # Rollins, Inc.
    "ROP",  # Roper Technologies
    "ROST",  # Ross Stores
    "RSG",  # Republic Services
    "RTX",  # RTX Corporation
    "RVTY",  # Revvity
    "SBAC",  # SBA Communications
    "SBUX",  # Starbucks
    "SCHW",  # Charles Schwab Corporation
    "SHW",  # Sherwin-Williams
    "SJM",  # J.M. Smucker Company (The)
    "SKYD",  # Skydance
    "SLB",  # Schlumberger
    "SMCI",  # Supermicro
    "SN",  # SharkNinja
    "SNA",  # Snap-on
    "SNDK",  # Sandisk
    "SNPS",  # Synopsys
    "SO",  # Southern Company
    "SOLV",  # Solventum
    "SPG",  # Simon Property Group
    "SPGI",  # S&P Global
    "SRE",  # Sempra
    "STE",  # Steris
    "STLD",  # Steel Dynamics
    "STT",  # State Street Corporation
    "STX",  # Seagate Technology
    "STZ",  # Constellation Brands
    "SW",  # Smurfit Westrock
    "SWK",  # Stanley Black & Decker
    "SWKS",  # Skyworks Solutions
    "SYF",  # Synchrony Financial
    "SYK",  # Stryker Corporation
    "SYY",  # Sysco
    "T",  # AT&T
    "TDG",  # TransDigm Group
    "TDY",  # Teledyne Technologies
    "TEL",  # TE Connectivity
    "TER",  # Teradyne
    "TFC",  # Truist Financial
    "TGT",  # Target Corporation
    "TJX",  # TJX Companies
    "TKO",  # TKO Group Holdings
    "TMO",  # Thermo Fisher Scientific
    "TMUS",  # T-Mobile US
    "TPL",  # Texas Pacific Land Corporation
    "TPR",  # Tapestry, Inc.
    "TRGP",  # Targa Resources
    "TRMB",  # Trimble Inc.
    "TROW",  # T. Rowe Price
    "TRV",  # Travelers Companies (The)
    "TSCO",  # Tractor Supply
    "TSLA",  # Tesla, Inc.
    "TSN",  # Tyson Foods
    "TT",  # Trane Technologies
    "TTWO",  # Take-Two Interactive
    "TWLO",  # Twilio
    "TXN",  # Texas Instruments
    "TXT",  # Textron
    "TYL",  # Tyler Technologies
    "UAL",  # United Airlines Holdings
    "UBER",  # Uber
    "UDR",  # UDR, Inc.
    "UHS",  # Universal Health Services
    "ULTA",  # Ulta Beauty
    "UNH",  # UnitedHealth Group
    "UNP",  # Union Pacific Corporation
    "UPS",  # United Parcel Service
    "URI",  # United Rentals
    "USB",  # U.S. Bancorp
    "V",  # Visa Inc.
    "VEEV",  # Veeva Systems
    "VICI",  # Vici Properties
    "VLO",  # Valero Energy
    "VLTO",  # Veralto
    "VMC",  # Vulcan Materials Company
    "VMRK",  # Vivmark Residential
    "VRSK",  # Verisk Analytics
    "VRSN",  # Verisign
    "VRT",  # Vertiv
    "VRTX",  # Vertex Pharmaceuticals
    "VST",  # Vistra Corp .
    "VTR",  # Ventas
    "VTRS",  # Viatris
    "VYLR",  # Vylor
    "VZ",  # Verizon
    "WAB",  # Wabtec
    "WAT",  # Waters Corporation
    "WDAY",  # Workday, Inc.
    "WDC",  # Western Digital
    "WEC",  # WEC Energy Group
    "WELL",  # Welltower
    "WFC",  # Wells Fargo
    "WM",  # Waste Management
    "WMB",  # Williams Companies
    "WMT",  # Walmart
    "WRB",  # W. R. Berkley Corporation
    "WSM",  # Williams-Sonoma, Inc.
    "WST",  # West Pharmaceutical Services
    "WTW",  # Willis Towers Watson
    "WY",  # Weyerhaeuser
    "WYNN",  # Wynn Resorts
    "XEL",  # Xcel Energy
    "XOM",  # ExxonMobil
    "XYL",  # Xylem Inc.
    "XYZ",  # Block, Inc.
    "YUM",  # Yum! Brands
    "ZBH",  # Zimmer Biomet
    "ZBRA",  # Zebra Technologies
    "ZTS",  # Zoetis
)

# Elenco unico dei due indici, senza ripetere i ticker in comune.
AZIONI_USA = tuple(sorted(set(SP_500 + NASDAQ_100)))

AZIONI_EUROPA = (
    # Italia (.MI)
    "RACE.MI",  # Ferrari
    "ENI.MI",  # Eni
    "ENEL.MI",  # Enel
    "ISP.MI",  # Intesa Sanpaolo
    "UCG.MI",  # UniCredit
    "LDO.MI",  # Leonardo
    "STLAM.MI",  # Stellantis
    "G.MI",  # Generali
    "PST.MI",  # Poste Italiane

    # Germania (.DE)
    "SAP.DE",  # SAP
    "SIE.DE",  # Siemens
    "ALV.DE",  # Allianz
    "DTE.DE",  # Deutsche Telekom
    "RHM.DE",  # Rheinmetall
    "BMW.DE",  # BMW
    "MBG.DE",  # Mercedes-Benz Group
    "IFX.DE",  # Infineon

    # Francia (.PA)
    "MC.PA",  # LVMH
    "OR.PA",  # L'Oréal
    "RMS.PA",  # Hermès
    "AIR.PA",  # Airbus
    "TTE.PA",  # TotalEnergies
    "SAN.PA",  # Sanofi
    "BNP.PA",  # BNP Paribas
    "SU.PA",  # Schneider Electric

    # Regno Unito (.L)
    "SHEL.L",  # Shell
    "AZN.L",  # AstraZeneca
    "HSBA.L",  # HSBC
    "ULVR.L",  # Unilever
    "RIO.L",  # Rio Tinto
    "RR.L",  # Rolls-Royce Holdings

    # Spagna (.MC)
    "SAN.MC",  # Banco Santander
    "BBVA.MC",  # BBVA
    "IBE.MC",  # Iberdrola
    "ITX.MC",  # Inditex
    "REP.MC",  # Repsol

    # Paesi Bassi (.AS)
    "ASML.AS",  # ASML
    "ADYEN.AS",  # Adyen
    "INGA.AS",  # ING Group
    "HEIA.AS",  # Heineken

    # Svizzera (.SW)
    "NESN.SW",  # Nestlé
    "NOVN.SW",  # Novartis
    "RO.SW",  # Roche, azione al portatore
    "UBSG.SW",  # UBS Group
    "ABBN.SW",  # ABB

    # Danimarca, Svezia, Norvegia, Finlandia, Belgio, Portogallo
    "NOVO-B.CO",  # Novo Nordisk
    "MAERSK-B.CO",  # A.P. Møller–Mærsk, classe B
    "VOLV-B.ST",  # Volvo AB, classe B
    "ERIC-B.ST",  # Ericsson, classe B
    "EQNR.OL",  # Equinor
    "NOKIA.HE",  # Nokia
    "ABI.BR",  # AB InBev
    "EDP.LS",  # EDP
)

FOREX = (
    # Coppie principali
    "EURUSD=X",  # EUR / USD
    "GBPUSD=X",  # GBP / USD
    "USDJPY=X",  # USD / JPY
    "USDCHF=X",  # USD / CHF
    "USDCAD=X",  # USD / CAD
    "AUDUSD=X",  # AUD / USD
    "NZDUSD=X",  # NZD / USD

    # Cross senza dollaro USA
    "EURGBP=X",  # EUR / GBP
    "EURJPY=X",  # EUR / JPY
    "EURCHF=X",  # EUR / CHF
    "EURAUD=X",  # EUR / AUD
    "EURCAD=X",  # EUR / CAD
    "EURNOK=X",  # EUR / NOK
    "EURSEK=X",  # EUR / SEK
    "GBPJPY=X",  # GBP / JPY
    "GBPCHF=X",  # GBP / CHF
    "AUDJPY=X",  # AUD / JPY
    "CADJPY=X",  # CAD / JPY
    "CHFJPY=X",  # CHF / JPY

    # Altre coppie con dollaro USA
    "USDMXN=X",  # USD / MXN
    "USDBRL=X",  # USD / BRL
    "USDZAR=X",  # USD / ZAR
    "USDTRY=X",  # USD / TRY
    "USDCNY=X",  # USD / CNY
    "USDINR=X",  # USD / INR
    "USDSGD=X",  # USD / SGD
)
