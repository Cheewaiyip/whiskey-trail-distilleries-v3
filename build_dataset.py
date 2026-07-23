import csv, json

# Schema: name, city, state, founded, status, type, parent_company, notable_brands, notes, source
# status: Active | Closed | Historic Site | Revived (closed then reopened under same/new ownership)
# founded: year as string; "c. XXXX" for approximate; "unknown" if not established

rows = []

def add(name, city, state, founded, status, wtype, parent, brands, notes, source):
    rows.append({
        "name": name, "city": city, "state": state, "founded": founded, "status": status,
        "type": wtype, "parent_company": parent, "notable_brands": brands, "notes": notes,
        "source": source
    })

WIKI = "Wikipedia"
TENN_ENCYC = "Tennessee Encyclopedia"
GENERAL = "General historical sources"
RECENTEATS = "Sku's Recent Eats: Complete List of American Whiskey Distilleries (as of 2017)"
VINEPAIR = "VinePair: The Oldest Distillery in Every State (2023)"

# ---------------- HISTORICAL / FOUNDATIONAL ----------------
add("George Washington's Distillery", "Mount Vernon", "VA", "1797", "Historic Site",
    "Rye Whiskey", "Mount Vernon Ladies' Association",
    "", "Reconstructed on original site; operated by Washington until 1799, one of the largest US distilleries of its time; today a working historic museum distillery.", GENERAL)

add("West Overton Distillery (Overholt)", "Scottdale", "PA", "1810", "Closed",
    "Monongahela Rye", "", "Old Overholt (brand continues, now made elsewhere)",
    "Abraham Overholt's original rye operation; closed at Prohibition (1919), never reopened; site now a museum.", GENERAL)

add("Broad Ford Distillery (Overholt)", "Broad Ford", "PA", "c. 1900", "Closed",
    "Monongahela Rye", "", "Old Overholt",
    "Larger, modernized Overholt plant; restarted after Repeal, finally closed 1951, ending large-scale Monongahela rye production.", GENERAL)

add("Bomberger's Distillery (historic Michter's site)", "Schaefferstown", "PA", "c. 1753", "Closed",
    "Rye/Bourbon", "", "Michter's (brand later revived independently in Kentucky)",
    "Claims to be on one of the oldest distilling sites in the US; operated under various names until closing in 1990. The Michter's brand was later relaunched with no operational link to this site.", GENERAL)

add("Old Prentice Distillery (now Four Roses)", "Lawrenceburg", "KY", "1818", "Active",
    "Bourbon", "Kirin (Four Roses)", "Four Roses",
    "Site has operated under several names; today the Four Roses Distillery.", GENERAL)

add("J.M. Atherton Company", "Louisville", "KY", "1867", "Closed", "Bourbon", "", "Atherton Whiskey",
    "One of the notable 19th-century Louisville whiskey houses; did not survive to present day.", WIKI)

add("Old Forester Distillery (Brown-Forman)", "Louisville", "KY", "1870", "Active",
    "Bourbon", "Brown-Forman", "Old Forester, Coopers' Craft, Early Times",
    "First bourbon sold exclusively in sealed bottles; one of only six distilleries licensed to sell existing stocks for medicinal use during Prohibition.", GENERAL)

add("Stitzel-Weller Distillery", "Louisville", "KY", "1935", "Closed",
    "Bourbon", "Diageo", "W.L. Weller, Old Fitzgerald (historic); Pappy Van Winkle lineage",
    "Legendary wheated-bourbon distillery associated with Pappy Van Winkle; stopped distilling in 1992. Diageo reopened the site as a visitor experience (not full production) in 2014.", WIKI)

add("Frankfort Distillery (Prohibition-era)", "Louisville", "KY", "c. 1870s", "Closed", "Bourbon",
    "", "Four Roses",
    "One of six distilleries permitted to sell bottled bourbon for medicinal purposes during Prohibition; predecessor to the modern Four Roses company.", GENERAL)

add("Schenley Distillery (Prohibition-era)", "Frankfort", "KY", "c. 1870s", "Closed", "Bourbon",
    "", "",
    "One of six Prohibition medicinal-whiskey permit holders; distillery site is now part of Buffalo Trace.", GENERAL)

add("National Distillers / Old Taylor Distillery", "Frankfort", "KY", "1887", "Revived",
    "Bourbon", "Peristyle LLC", "Old Taylor (historic); now Castle & Key",
    "One of six Prohibition medicinal-whiskey permit holders; the historic Old Taylor site sat abandoned for decades before reopening in 2016 as Castle & Key.", GENERAL)

add("Glenmore Distillery (Prohibition-era)", "Owensboro", "KY", "1870", "Closed", "Bourbon",
    "Sazerac", "", "One of six Prohibition medicinal-whiskey permit holders; later folded into Sazerac's holdings.", GENERAL)

add("A. Ph. Stitzel Distillery (Prohibition-era)", "Louisville", "KY", "c. 1870s", "Closed", "Bourbon",
    "", "Stitzel-Weller lineage",
    "One of six Prohibition medicinal-whiskey permit holders; merged into what became Stitzel-Weller.", GENERAL)

add("Jack Daniel Distillery", "Lynchburg", "TN", "1866", "Active", "Tennessee Whiskey",
    "Brown-Forman", "Jack Daniel's",
    "Registered as America's oldest registered distillery; closed by local prohibition 1910-1938, reopened after a county vote.", TENN_ENCYC)

add("Cascade Hollow / George Dickel Distillery", "Tullahoma", "TN", "1878", "Active", "Tennessee Whiskey",
    "Diageo", "George Dickel",
    "George Dickel bought into the Cascade Hollow distillery in 1878; one of only two legal Tennessee whiskey distilleries for much of the 20th century.", TENN_ENCYC)

add("A. Smith Bowman Distillery", "Fredericksburg", "VA", "1934", "Active", "Bourbon", "Sazerac",
    "Virginia Gentleman, Bowman Brothers",
    "Founded the day after Prohibition's repeal; the only legal whiskey distillery in Virginia for much of the mid-20th century.", WIKI)

# ---------------- MAJOR CURRENT INDUSTRIAL PRODUCERS (KY) ----------------
add("Buffalo Trace Distillery", "Frankfort", "KY", "1773 (site)", "Active", "Bourbon/Rye", "Sazerac Co.",
    "Buffalo Trace, Eagle Rare, Blanton's, E.H. Taylor, Van Winkle, W.L. Weller, Sazerac Rye",
    "Formerly George T. Stagg / Ancient Age Distillery; one of the most decorated distilleries in the US.", RECENTEATS)

add("Heaven Hill (Bernheim Distillery)", "Louisville", "KY", "1935", "Active", "Bourbon/Rye/Wheat/Corn",
    "Heaven Hill Brands", "Evan Williams, Elijah Craig, Larceny, Rittenhouse Rye, Mellow Corn",
    "Last major family-owned distillery in Kentucky; distills at the Bernheim plant in Louisville.", RECENTEATS)

add("Jim Beam Distillery", "Clermont & Boston", "KY", "1795", "Active", "Bourbon/Rye", "Beam Suntory",
    "Jim Beam, Knob Creek, Booker's, Basil Hayden's, Baker's, Old Grand-Dad, Old Crow, Old Overholt",
    "One of the largest and best-known bourbon producers in the world.", RECENTEATS)

add("Barton 1792 Distillery", "Bardstown", "KY", "1879", "Active", "Bourbon", "Sazerac Co.",
    "1792 Ridgemont Reserve, Very Old Barton, Ten High, Kentucky Gentleman",
    "Large-volume distillery producing many private-label and value bourbon brands.", RECENTEATS)

add("Four Roses Distillery", "Lawrenceburg", "KY", "1888", "Active", "Bourbon", "Kirin Holdings",
    "Four Roses", "Known for its ten distinct bourbon recipes (5 mashbills x 2 yeast strains).", RECENTEATS)

add("Maker's Mark Distillery", "Loretto", "KY", "1953", "Active", "Bourbon", "Beam Suntory",
    "Maker's Mark, Maker's 46", "Known for its wax-dipped bottles and wheated bourbon mashbill.", RECENTEATS)

add("Wild Turkey Distillery", "Lawrenceburg", "KY", "1869", "Active", "Bourbon/Rye", "Campari Group",
    "Wild Turkey, Russell's Reserve", "High-rye bourbon producer; sold by Pernod Ricard to Campari in 2009.", RECENTEATS)

add("Woodford Reserve Distillery (Labrot & Graham)", "Versailles", "KY", "1780s (site)", "Active",
    "Bourbon", "Brown-Forman", "Woodford Reserve",
    "Historic site revived by Brown-Forman in 1996; smallest-volume of the major KY distilleries, known for pot-still bourbon.", RECENTEATS)

add("Michter's Distillery (Fort Nelson)", "Louisville (Shively)", "KY", "2015", "Active", "Bourbon/Rye",
    "Michter's Distillery LLC", "Michter's",
    "Modern distillery unrelated to the historic Pennsylvania Michter's/Bomberger's site; brand revived in the 1990s using sourced whiskey before building this plant.", RECENTEATS)

add("New Riff Distilling", "Newport", "KY", "2014", "Active", "Bourbon/Rye", "",
    "New Riff, O.K.I.", "Founded by former owners of The Party Source liquor store.", RECENTEATS)

add("Willett Distillery", "Bardstown", "KY", "1936 (orig.) / 2012 (revived)", "Revived", "Bourbon/Rye",
    "Kentucky Bourbon Distillers", "Willett, Old Bardstown, Noah's Mill",
    "Independent bottler that resumed in-house distilling in 2012 after decades of sourcing.", RECENTEATS)

add("Castle & Key Distillery (Old Taylor)", "Frankfort", "KY", "2016 (revived)", "Revived", "Bourbon/Rye",
    "Peristyle LLC", "Castle & Key",
    "Rebuilt from the ruins of the historic Old Taylor Distillery (1887).", RECENTEATS)

add("Kentucky Peerless Distilling Co.", "Louisville", "KY", "2014", "Active", "Bourbon/Rye", "",
    "Peerless", "Revival of the historic Peerless brand, shuttered by Prohibition.", RECENTEATS)

add("Wilderness Trail Distillery", "Danville", "KY", "2013", "Active", "Bourbon/Rye", "",
    "Wilderness Trail", "", RECENTEATS)

add("Limestone Branch Distillery", "Lebanon", "KY", "2011", "Active", "Bourbon/Rye/Moonshine",
    "Luxco (part owner)", "Yellowstone, Minor Case",
    "Operated by members of the Beam family.", RECENTEATS)

add("Jeptha Creed Distillery", "Shelbyville", "KY", "2016", "Active", "Bourbon", "", "Jeptha Creed",
    "", RECENTEATS)

add("O.Z. Tyler Distillery (formerly Medley)", "Owensboro", "KY", "2016 (reopened)", "Active",
    "Bourbon/Rye", "Terressentia Corp.", "O.Z. Tyler",
    "Site formerly home to the historic Medley Distillery.", RECENTEATS)

add("Old Pogue Distillery", "Maysville", "KY", "2012 (revived) / orig. 1876", "Revived",
    "Bourbon/Rye", "", "Old Pogue, Limestone Landing",
    "Original distillery closed in the 1940s; brand survived as an independent bottler until the family reopened a new distillery in 2012.", RECENTEATS)

add("MB Roland Distillery", "Pembroke", "KY", "2009", "Active", "Bourbon/Corn Whiskey", "",
    "MB Roland", "One of the first modern microdistilleries in Kentucky.", RECENTEATS)

add("Corsair Distillery (Bowling Green)", "Bowling Green", "KY", "c. 2010", "Active",
    "Experimental/Malt", "", "Corsair Triple Smoke", "Also operates a second location in Nashville, TN.", RECENTEATS)

add("Alltech Lexington Brewing & Distilling Co.", "Lexington", "KY", "c. 2010", "Active",
    "Bourbon/Malt", "Alltech", "Town Branch, Pearse Lyons Reserve", "", RECENTEATS)

add("Barrel House Distilling Co.", "Lexington", "KY", "c. 2009", "Active", "Bourbon", "",
    "Barrel House Bourbon, Rock Castle", "", RECENTEATS)

add("Bluegrass Distillers", "Lexington", "KY", "c. 2015", "Active", "Bourbon/Rye/Corn", "", "", "", RECENTEATS)

add("Boone County Distilling Co.", "Independence", "KY", "c. 2016", "Active", "Bourbon", "",
    "Eighteen 33, Tanner's Curse", "", RECENTEATS)

add("Boundary Oak Distillery", "Clermont (Bullitt Co.)", "KY", "c. 2014", "Active", "Bourbon/Moonshine",
    "", "", "", RECENTEATS)

add("Glenns Creek Distilling", "Frankfort", "KY", "c. 2013", "Active", "Bourbon/Rye", "",
    "OCD, Ryskie Rye", "", RECENTEATS)

add("Kentucky Artisan Distillery (Copperhead)", "Crestwood", "KY", "c. 2012", "Active",
    "Bourbon/Rye (contract distilling)", "", "Whiskey Row",
    "Distills and bottles for numerous other brands (Jefferson's, Barrell Craft, etc.).", RECENTEATS)

add("Neeley Family Distilling", "Sparta", "KY", "c. 2015", "Active", "Bourbon/Moonshine", "",
    "", "", RECENTEATS)

add("Second Sight Spirits", "Ludlow", "KY", "c. 2015", "Active", "Bourbon", "", "", "", RECENTEATS)

add("Three Boys Farm Distillery (fmr. Whiskey Thief)", "Frankfort", "KY", "c. 2014", "Active",
    "Bourbon/Rye", "", "", "", RECENTEATS)

add("Dueling Grounds Distillery", "Franklin", "KY", "c. 2015", "Active", "Bourbon/White Whiskey", "",
    "", "", RECENTEATS)

# ---------------- MGP / INDIANA ----------------
add("MGP Ingredients (fmr. LDI / Seagram's)", "Lawrenceburg", "IN", "1847", "Active",
    "Bourbon/Rye/Wheat/Malt (contract distilling)", "MGP Ingredients Inc.",
    "Metze's Medley, George Remus",
    "One of the largest sourced-whiskey suppliers in the US; whiskey from this plant appears (often unlabeled) in dozens of other brands nationwide.", RECENTEATS)

add("Starlight Distillery (Huber's Orchard, Winery & Distillery)", "Borden", "IN", "c. 2013", "Active",
    "Bourbon", "", "Starlight, Carl T.", "Family farm/orchard/winery/distillery.", RECENTEATS)

add("Hotel Tango Artisan Distillery", "Indianapolis", "IN", "c. 2014", "Active", "Bourbon/Malt/Rye",
    "", "", "", RECENTEATS)

add("Cardinal Spirits", "Bloomington", "IN", "2014", "Active", "Bourbon/Rye/Malt", "", "", "", RECENTEATS)

add("Three Rivers Distilling Co.", "Fort Wayne", "IN", "c. 2013", "Active", "Bourbon/Corn Whiskey", "",
    "", "", RECENTEATS)

add("West Fork Whiskey Co.", "Indianapolis", "IN", "c. 2012", "Active", "Corn Whiskey/Bourbon", "",
    "", "", RECENTEATS)

# ---------------- TENNESSEE (craft) ----------------
add("Nelson's Green Brier Distillery", "Nashville", "TN", "2014 (revived) / orig. 1860s", "Revived",
    "Tennessee Whiskey", "", "Belle Meade Bourbon, Nelson's Green Brier",
    "Revival of a 19th-century Nashville whiskey family business shut down by state prohibition in 1909.", GENERAL)

add("Corsair Distillery (Nashville)", "Nashville", "TN", "c. 2010", "Active", "Experimental/Malt", "",
    "", "Second location of the Kentucky-founded Corsair brand.", RECENTEATS)

add("Company Distilling", "Townsend / Nashville", "TN", "2020", "Active", "Tennessee Whiskey", "",
    "", "Newer Tennessee entrant founded post-2017 (outside the primary 2017 source; included for currency).", GENERAL)

add("Uncle Nearest, Inc.", "Shelbyville", "TN", "2017", "Active", "Tennessee Whiskey", "",
    "Uncle Nearest 1856", "Honors Nathan 'Nearest' Green, the enslaved distiller who taught Jack Daniel to distill; founded post-dating the 2017 source list.", GENERAL)

# ---------------- TEXAS ----------------
add("Garrison Brothers Distillery", "Hye", "TX", "2006", "Active", "Bourbon", "",
    "Garrison Brothers", "First legal bourbon distillery in Texas history.", GENERAL)

add("Balcones Distilling", "Waco", "TX", "2008", "Active", "Texas Single Malt/Corn Whiskey", "",
    "Baby Blue, Balcones Texas Single Malt", "Baby Blue was the first legally produced and sold whiskey in Texas post-Prohibition.", GENERAL)

# ---------------- VIRGINIA (craft) ----------------
add("Catoctin Creek Distilling Co.", "Purcellville", "VA", "2009", "Active", "Rye", "",
    "Roundhouse Rye", "Started with a 100-gallon still; early entrant in the modern craft-rye wave.", GENERAL)

add("Copper Fox Distillery", "Sperryville", "VA", "2000", "Active", "Single Malt", "",
    "Wasmund's Single Malt", "Uses Scottish floor-malting techniques with fruitwood-smoked barley.", GENERAL)

# ---------------- NEW YORK (craft) ----------------
add("Kings County Distillery", "Brooklyn", "NY", "2010", "Active", "Bourbon/Moonshine", "",
    "Kings County Bourbon", "First whiskey distillery to open in New York City post-Prohibition; founding member of the Empire Rye Whiskey Association.", WIKI)

add("Van Brunt Stillhouse", "Brooklyn", "NY", "2012", "Active", "Bourbon/Rye", "", "",
    "", GENERAL)

add("Hillrock Estate Distillery", "Ancram", "NY", "c. 2012", "Active", "Bourbon/Rye", "",
    "Hillrock Solera Aged Bourbon",
    "One of the few 'field-to-glass' US whiskey producers, floor-malting estate-grown grain.", GENERAL)

# ---------------- PACIFIC NORTHWEST / UTAH ----------------
add("High West Distillery", "Park City", "UT", "2007", "Active", "Rye/Bourbon (blends & own distillate)",
    "", "High West Rendezvous Rye, Double Rye",
    "First legally licensed distillery in Utah since Prohibition.", GENERAL)

add("Westland Distillery", "Seattle", "WA", "2011", "Active", "American Single Malt", "",
    "Westland American Single Malt",
    "Co-founder of the American Single Malt Whiskey Commission (2016).", GENERAL)

add("Copperworks Distilling Co.", "Seattle", "WA", "2013", "Active", "American Single Malt", "",
    "Copperworks American Single Malt", "", GENERAL)

add("Westward Whiskey", "Portland", "OR", "2004", "Active", "American Single Malt", "",
    "Westward American Single Malt",
    "Co-founder of the American Single Malt Whiskey Commission (2016).", GENERAL)

# ---------------- CRAFT DISTILLERIES BY STATE (as catalogued by Sku's Recent Eats, ~2017 snapshot) ----------------

# Alabama
add("Gibson Distilling Co.", "Dothan", "AL", "c. 2015", "Active", "Bourbon/Corn/Rye", "",
    "George Gibson Whiskey", "", RECENTEATS)
add("John Emerald Distilling Co.", "Opelika", "AL", "c. 2014", "Active", "Single Malt", "", "", "", RECENTEATS)
add("Yellow Hammer Spirits", "Calera", "AL", "c. 2013", "Active", "Corn Whiskey", "", "", "", RECENTEATS)

# Alaska
add("Alaska Distillery", "Wasilla", "AK", "c. 2008", "Active", "Whiskey", "", "Alaska Outlaw Whiskey",
    "Marketed as the northernmost whiskey distillery in the US.", RECENTEATS)
add("Port Chilkoot Distillery", "Haines", "AK", "c. 2011", "Active", "Corn Whiskey/Bourbon/Rye", "",
    "12 Volts Moonshine, Boatwright Bourbon", "", RECENTEATS)

# Arizona
add("Arizona Distilling Co.", "Tempe", "AZ", "c. 2011", "Active", "Bourbon/Rye/Wheat/Malt", "",
    "Copper City Bourbon, Park Rye", "", RECENTEATS)
add("Hamilton Distillers", "Tucson", "AZ", "c. 2011", "Active", "Malt Whiskey", "", "Del Bac Whiskey",
    "Mesquite-smoked malt whiskey.", RECENTEATS)

# Arkansas
add("Rock Town Distillery", "Little Rock", "AR", "2010", "Active", "Bourbon/Rye/Malt/Corn", "",
    "Rock Town Bourbon", "One of the first legal distilleries in Arkansas post-Prohibition.", RECENTEATS)

# California
add("Anchor Distilling (Old Potrero)", "San Francisco", "CA", "1993", "Active", "Rye", "The Griffin Group",
    "Old Potrero Single Malt Rye", "One of the first modern American craft whiskey distilleries.", RECENTEATS)
add("St. George Spirits", "Alameda", "CA", "1982", "Active", "Single Malt/Bourbon", "",
    "St. George Single Malt, Baller Single Malt", "One of the oldest craft distilleries in the US.", RECENTEATS)
add("Charbay Distillery", "St. Helena", "CA", "1983", "Active", "Hop-Flavored Whiskey", "",
    "Charbay R5, Charbay S", "", RECENTEATS)
add("Spirit Works Distillery", "Sebastopol", "CA", "c. 2012", "Active", "Wheat/Rye/Triticale Whiskey",
    "", "", "", RECENTEATS)
add("Sonoma County Distilling Co.", "Rohnert Park", "CA", "c. 2010", "Active", "Bourbon/Rye/Wheat", "",
    "West of Kentucky Bourbon, Sonoma Rye", "", RECENTEATS)
add("Lost Spirits Distillery", "Los Angeles", "CA", "c. 2010", "Active", "Peated Single Malt", "",
    "Seascape, Leviathan", "", RECENTEATS)

# Colorado
add("Stranahan's Colorado Whiskey", "Denver", "CO", "2004", "Active", "Single Malt", "Proximo Spirits",
    "Stranahan's", "One of the first and best-known modern American single malts.", RECENTEATS)
add("Breckenridge Distillery", "Breckenridge", "CO", "2008", "Active", "Bourbon", "",
    "Breckenridge Bourbon", "Claims to be the highest-altitude distillery in the world.", RECENTEATS)
add("Laws Whiskey House", "Denver", "CO", "c. 2011", "Active", "Bourbon/Rye/Wheat/Malt", "",
    "A.D. Laws", "", RECENTEATS)
add("Leopold Bros.", "Denver", "CO", "1999", "Active", "American Whiskey/Rye", "",
    "Leopold Bros. Maryland Style Rye", "", RECENTEATS)
add("Peach Street Distillers", "Palisade", "CO", "c. 2005", "Active", "Bourbon/Rye/Malt", "",
    "Colorado Straight Bourbon", "", RECENTEATS)
add("Distillery 291", "Colorado Springs", "CO", "c. 2011", "Active", "Colorado Whiskey/Rye", "",
    "291 Colorado Whiskey", "", RECENTEATS)
add("Deerhammer Distilling Co.", "Buena Vista", "CO", "c. 2012", "Active", "Malt Whiskey", "",
    "Deerhammer Single Malt", "", RECENTEATS)
add("Wood's High Mountain Distillery", "Salida", "CO", "c. 2012", "Active", "Malt Whiskey", "",
    "Tenderfoot Whiskey", "", RECENTEATS)

# Connecticut
add("Litchfield Distillery", "Litchfield", "CT", "c. 2011", "Active", "Bourbon", "", "Krofters Bourbon",
    "", RECENTEATS)

# Delaware
add("Painted Stave Distilling", "Smyrna", "DE", "c. 2013", "Active", "Corn/Malt/Rye/Bourbon", "",
    "", "", RECENTEATS)
add("Dogfish Head Distilling Co.", "Milton", "DE", "c. 2015", "Active", "Malt Whiskey", "",
    "", "Distilling offshoot of the Dogfish Head brewery.", RECENTEATS)

# Washington, D.C.
add("One Eight Distilling", "Washington", "DC", "2015", "Active", "Rye/Bourbon/Single Malt", "",
    "Rock Creek Whiskey", "", RECENTEATS)
add("New Columbia Distillers", "Washington", "DC", "2011", "Active", "Rye", "", "Green Hat Gin lineage",
    "", RECENTEATS)

# Florida
add("St. Augustine Distillery", "St. Augustine", "FL", "c. 2013", "Active", "Bourbon", "", "", "", RECENTEATS)
add("Florida Farm Distillers", "Umatilla", "FL", "c. 2013", "Active", "Bourbon-style/Rye", "",
    "Palm Ridge Reserve", "", RECENTEATS)

# Georgia
add("ASW Distillery", "Atlanta", "GA", "c. 2013", "Active", "Bourbon/Malt", "",
    "Fiddler Bourbon, Resurgens", "", RECENTEATS)
add("Thirteenth Colony Distilleries", "Americus", "GA", "c. 2009", "Active", "Bourbon/Rye/Corn", "",
    "13th Colony Southern Bourbon", "", RECENTEATS)
add("Ivy Mountain Distillery", "Mt. Airy", "GA", "c. 2012", "Active", "Corn Whiskey", "",
    "Ivy Mountain Georgia Sour Mash Whiskey", "", RECENTEATS)

# Idaho
add("Grand Teton Distillery", "Driggs", "ID", "c. 2011", "Active", "Bourbon/Vodka", "",
    "Colter's Run Bourbon", "Known primarily for potato vodka.", RECENTEATS)

# Illinois
add("Koval Distillery", "Chicago", "IL", "2008", "Active", "Bourbon/Rye/Millet/Oat/Four Grain", "",
    "Koval", "One of the first distilleries to open in Chicago post-Prohibition.", RECENTEATS)
add("FEW Spirits", "Evanston", "IL", "2011", "Active", "Bourbon/Rye/Malt", "", "FEW Bourbon", "", RECENTEATS)
add("Whiskey Acres Distilling Co.", "DeKalb", "IL", "2014", "Active", "Bourbon/Rye/Corn", "",
    "Whiskey Acres", "Grows its own heirloom grains on a 2,000-acre family farm.", RECENTEATS)
add("Blaum Bros. Distilling Co.", "Galena", "IL", "c. 2012", "Active", "Bourbon/Rye/Wheat/Malt", "",
    "Knotter Bourbon", "", RECENTEATS)

# Iowa
add("Cedar Ridge Distillery", "Swisher", "IA", "c. 2005", "Active", "Bourbon/Rye/Wheat/Malt", "",
    "Iowa Bourbon", "", RECENTEATS)
add("Mississippi River Distilling Co.", "Le Claire", "IA", "c. 2010", "Active", "Rye/Bourbon", "",
    "Cody Road", "", RECENTEATS)

# Kansas
add("Union Horse Distilling Co. (fmr. Dark Horse)", "Lenexa", "KS", "c. 2011", "Active",
    "White Whiskey/Bourbon/Rye", "", "Reunion Rye", "", RECENTEATS)
add("High Plains Distillery", "Atchison", "KS", "2005", "Active", "Bourbon/Light Whiskey", "",
    "Most Wanted Kansas Bourbon", "Listed by VinePair as Kansas's oldest continuously active distillery.", VINEPAIR)

# Louisiana
add("Atelier Vie", "New Orleans", "LA", "c. 2014", "Active", "Rice Whiskey/Bourbon", "",
    "Horned Hare Bourbon (sourced)", "", RECENTEATS)

# ---------------- ADDITIONAL STATES ----------------
add("WhistlePig Farm", "Shoreham", "VT", "2007", "Active", "Rye", "",
    "WhistlePig Straight Rye", "Began as a sourced-whiskey bottler; now distills its own rye on-site as well.", GENERAL)

add("Sagamore Spirit", "Baltimore", "MD", "c. 2013 (co.) / 2021 (distillery-made release)", "Active",
    "Rye", "Under Armour founder-backed", "Sagamore Spirit Straight Rye",
    "Named for the Sagamore Farm; part of a broader revival of Maryland's historic rye whiskey tradition (home to Pikesville and Sherwood ryes before Prohibition).", GENERAL)

add("Willie's Distillery", "Ennis", "MT", "2010", "Active", "Whiskey/Moonshine", "",
    "Montana Moonshine", "", GENERAL)

add("Wollersheim Distillery", "Prairie du Sac", "WI", "c. 2013 (distilling) / 1972 (winery)", "Active",
    "Bourbon/Brandy", "", "", "Family winery with roots in 19th-century Wisconsin viticulture; added distilling in the 2010s.", GENERAL)

add("Driftless Glen Distillery", "Baraboo", "WI", "2012", "Active", "Bourbon/Rye", "", "", "", GENERAL)

add("Journeyman Distillery", "Three Oaks", "MI", "2011", "Active", "Bourbon/Rye/Wheat", "",
    "Featherbone Bourbon, Ravenswood Rye", "", GENERAL)

add("Cleveland Whiskey", "Cleveland", "OH", "c. 2012", "Active", "Bourbon/Rye", "",
    "Cleveland Whiskey", "Known for accelerated-maturation ('rapid aging') techniques.", GENERAL)

# ---------------- REMAINING STATES (round 2) ----------------

# Hawaii
add("Kolani Distillers", "Kailua-Kona", "HI", "2006", "Active", "Whiskey", "", "",
    "Listed by VinePair as Hawaii's oldest continuously active distillery.", VINEPAIR)

# Maine
add("Maine Distilleries (Cold River)", "Freeport", "ME", "2005", "Active", "Whiskey/Vodka", "", "",
    "", VINEPAIR)

# Michigan (in addition to Journeyman, added earlier)
add("Temperance Distilling Co.", "Ann Arbor", "MI", "1998", "Active", "Whiskey", "", "",
    "Listed by VinePair as Michigan's oldest continuously active distillery.", VINEPAIR)

# Minnesota
add("Phillips Distilling Co.", "Minneapolis", "MN", "1935", "Active", "Whiskey (blended)", "", "",
    "Listed by VinePair as Minnesota's oldest continuously active distillery; primarily known for vodka and liqueurs.", VINEPAIR)
add("11 Wells Spirits", "St. Paul", "MN", "c. 2012", "Active", "Bourbon/Rye", "", "", "", GENERAL)
add("O'Shaughnessy Distilling Co.", "Minneapolis", "MN", "c. 2018", "Active", "Irish-American Whiskey",
    "", "Keeper's Heart", "Master distiller Brian Nation formerly of Midleton (Ireland).", GENERAL)

# Mississippi
add("Cathead Distillery", "Jackson", "MS", "2010", "Active", "Bourbon/Vodka/Gin", "", "",
    "First legal distillery in Mississippi.", GENERAL)
add("Crittenden Distillery", "Kiln", "MS", "2015", "Active", "Bourbon", "", "",
    "Family-run small-batch operation.", GENERAL)
add("Rich Grain Distilling", "Canton", "MS", "2016", "Closed", "Bourbon", "", "Mississippi Memory",
    "Third legal distillery in Mississippi; closed in 2020, citing pandemic impact.", GENERAL)

# Missouri
add("Holladay Distillery", "Weston", "MO", "1856", "Active", "Bourbon", "Missouri Ridge Distilling Co.",
    "McCormick", "Oldest distillery west of the Mississippi River still operating on its original site.", GENERAL)

# Nebraska
add("Willow Springs Distilling Company", "Omaha", "NE", "1866", "Closed", "Whiskey", "", "",
    "Nebraska's first distillery; grew to become the third-largest distillery in the US before the Great Depression. No longer operating.", GENERAL)
add("Cooper's Chase Distillery", "Ashland", "NE", "2009", "Active", "Whiskey", "", "",
    "Listed by VinePair as Nebraska's oldest continuously active distillery.", VINEPAIR)

# Nevada
add("Frey Ranch Farmers & Distillers", "Fallon", "NV", "2006", "Active", "Bourbon/Rye/Wheat", "", "",
    "Grain-to-glass distillery growing its own grain; listed by VinePair as Nevada's oldest continuously active distillery.", VINEPAIR)

# New Hampshire
add("Flag Hill Distillery", "Lee", "NH", "2004", "Active", "Whiskey", "", "",
    "Listed by VinePair as New Hampshire's oldest continuously active distillery.", VINEPAIR)
add("Tamworth Distilling", "Tamworth", "NH", "2015", "Active", "Whiskey (varied)", "", "", "", GENERAL)

# New Jersey
add("Laird & Company", "Scobeyville", "NJ", "1780", "Active", "Applejack/Whiskey", "",
    "Laird's Straight Bourbon (newer release)",
    "America's oldest licensed distillery, primarily known for apple brandy (applejack); the operating business dates to 1780, with family distilling tradition claimed back to the 1690s-1700s.", VINEPAIR)
add("Jersey Spirits Distilling Co.", "Fairfield Township", "NJ", "2015", "Active", "White/Bourbon-mash Whiskey",
    "", "Barnegat White Whiskey",
    "First to distill and offer a true whiskey product in New Jersey since before Prohibition.", GENERAL)

# New Mexico
add("Santa Fe Spirits", "Santa Fe", "NM", "2010", "Active", "Single Malt", "", "Colkegan Single Malt",
    "Listed by VinePair as New Mexico's oldest continuously active distillery.", VINEPAIR)

# North Carolina
add("Piedmont Distillers", "Madison", "NC", "2005", "Active", "Corn Whiskey/Moonshine", "",
    "Midnight Moon",
    "North Carolina's first legal distillery since Prohibition; listed by VinePair as the state's oldest continuously active distillery.", VINEPAIR)
add("Broad Branch Distillery", "Winston-Salem", "NC", "2013", "Active", "Whiskey/Rum", "", "", "", GENERAL)
add("Southern Grace Distilleries", "Mount Pleasant", "NC", "c. 2013", "Active", "Bourbon", "",
    "Conviction Bourbon", "Housed in a former county prison.", GENERAL)

# North Dakota
add("Maple River Distillery", "Casselton", "ND", "2009", "Active", "Whiskey/Vodka", "", "",
    "Listed by VinePair as North Dakota's oldest continuously active distillery.", VINEPAIR)

# Ohio (in addition to Cleveland Whiskey, added earlier)
add("Woodstone Creek Distillery", "Cincinnati", "OH", "1998", "Active", "Bourbon/Single Malt/Rye", "",
    "", "Listed by VinePair as Ohio's oldest continuously active distillery.", VINEPAIR)

# Oklahoma
add("Prairie Wolf Spirits", "Wheatland", "OK", "2013", "Active", "Whiskey", "", "",
    "Listed by VinePair as Oklahoma's oldest continuously active distillery.", VINEPAIR)
add("Hochatown Distilling Co.", "Broken Bow", "OK", "2015", "Active", "Bourbon", "", "Loyal & True Reserve",
    "", GENERAL)

# Oregon (in addition to Westward Whiskey, added earlier)
add("Hood River Distillers", "Hood River", "OR", "1934", "Active", "Whiskey (blended/sourced + own)",
    "", "Pendleton Whisky (Canadian-sourced, bottled/blended in OR)",
    "Listed by VinePair as Oregon's oldest continuously active distillery.", VINEPAIR)

# Rhode Island
add("Newport Distilling Company", "Newport", "RI", "2006", "Active", "Whiskey", "", "",
    "Listed by VinePair as Rhode Island's oldest continuously active distillery.", VINEPAIR)
add("Sons of Liberty Spirits Co.", "South Kingstown", "RI", "c. 2011", "Active", "American Single Malt",
    "", "Battle Cry", "", GENERAL)

# South Carolina
add("Firefly Distillery", "Timmonsville", "SC", "2005", "Active", "Whiskey/Moonshine", "", "",
    "Listed by VinePair as South Carolina's oldest continuously active distillery; also a joint-venture partner for Buffalo Trace's Firefly Moonshine.", VINEPAIR)

# South Dakota
add("Dakota Spirits Distillery", "Pierre", "SD", "2006", "Active", "Whiskey", "", "",
    "Listed by VinePair as South Dakota's oldest continuously active distillery.", VINEPAIR)

# Texas (in addition to Garrison Brothers and Balcones, added earlier)
add("Mockingbird Distillery", "Wimberley", "TX", "1995", "Active", "Whiskey", "", "",
    "Listed by VinePair as Texas's oldest continuously active distillery, predating both Garrison Brothers and Balcones.", VINEPAIR)

# Vermont (in addition to WhistlePig, added earlier)
add("Vermont Spirits Distilling Co.", "Quechee", "VT", "1999", "Active", "Whiskey/Vodka", "", "",
    "Listed by VinePair as Vermont's oldest continuously active distillery.", VINEPAIR)

# Washington (in addition to Westland and Copperworks, added earlier)
add("Dry Fly Distilling", "Spokane", "WA", "2007", "Active", "Bourbon/Wheat Whiskey", "", "",
    "Listed by VinePair as Washington's oldest continuously active distillery.", VINEPAIR)

# West Virginia
add("West Virginia Distilling Co.", "Morgantown", "WV", "1999", "Active", "Whiskey", "", "",
    "Listed by VinePair as West Virginia's oldest continuously active distillery.", VINEPAIR)
add("Smooth Ambler Spirits", "Maxwelton", "WV", "2009", "Active", "Bourbon/Rye", "",
    "Smooth Ambler Old Scout", "", GENERAL)

# Wisconsin (in addition to Wollersheim and Driftless Glen, added earlier)
add("Great Lakes Distillery", "Milwaukee", "WI", "2004", "Active", "Whiskey/Vodka/Gin", "", "",
    "Listed by VinePair as Wisconsin's oldest continuously active distillery.", VINEPAIR)

# Wyoming
add("Wyoming Whiskey", "Kirby", "WY", "2006 (founded) / 2009 (first distilling)", "Active", "Bourbon",
    "", "Wyoming Whiskey",
    "Listed by VinePair as Wyoming's oldest continuously active distillery.", VINEPAIR)
add("Brush Creek Distillery", "Saratoga", "WY", "c. 2016", "Active", "Bourbon/Rye", "", "", "", GENERAL)

# ---------------- CROSS-CHECK ADDITIONS FOR ALREADY-COVERED STATES ----------------
add("Westford Hills Distillers", "Avon", "CT", "1997", "Active", "Whiskey", "", "",
    "Listed by VinePair as Connecticut's oldest continuously active distillery.", VINEPAIR)

add("North Shore Distillery", "Lake Bluff", "IL", "2004", "Active", "Malt Whiskey/Bourbon", "", "",
    "Listed by VinePair as Illinois's oldest continuously active distillery.", VINEPAIR)

add("Distilled Resources Inc.", "Idaho Falls", "ID", "1988", "Active", "Whiskey (contract distilling)",
    "", "", "Contract distiller; listed by VinePair as Idaho's oldest continuously active distillery.", VINEPAIR)

add("Windon Distilling Co. (Blackwater)", "Berlin", "MD", "2012", "Active", "Whiskey", "",
    "Sloop Betty", "Listed by VinePair as Maryland's oldest continuously active distillery.", VINEPAIR)

# ---------------------------------------------------------------------------
# SCOPE FILTER: as of the "whiskey trail" narrowing, output is restricted to
# Kentucky, Tennessee, and West Virginia. The full 50-state research above is
# left in place (rows list) so it isn't lost -- only the exported files are
# filtered. Remove or change WHISKEY_TRAIL_STATES to widen scope again.
# ---------------------------------------------------------------------------
WHISKEY_TRAIL_STATES = {"KY", "TN", "WV"}
all_rows = rows
rows = [r for r in all_rows if r["state"] in WHISKEY_TRAIL_STATES]

# sort by state then name for readability
rows.sort(key=lambda r: (r["state"], r["name"]))

fieldnames = ["name", "city", "state", "founded", "status", "type", "parent_company",
              "notable_brands", "notes", "source"]

with open("american_whiskey_distilleries.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    w.writerows(rows)

with open("american_whiskey_distilleries.json", "w", encoding="utf-8") as f:
    json.dump(rows, f, indent=2, ensure_ascii=False)

print(f"Total rows (filtered to {sorted(WHISKEY_TRAIL_STATES)}): {len(rows)}")
print(f"(full unfiltered research set: {len(all_rows)} rows across "
      f"{len(set(r['state'] for r in all_rows))} states)")
states = sorted(set(r["state"] for r in rows))
print(f"States covered ({len(states)}): {', '.join(states)}")
print(f"Active: {sum(1 for r in rows if r['status']=='Active')}")
print(f"Closed: {sum(1 for r in rows if r['status']=='Closed')}")
print(f"Historic Site: {sum(1 for r in rows if r['status']=='Historic Site')}")
print(f"Revived: {sum(1 for r in rows if r['status']=='Revived')}")
