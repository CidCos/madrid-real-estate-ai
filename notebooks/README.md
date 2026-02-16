# 📊 EDA & Modeling: Rental Prices in Madrid

A total of 670 listings were scraped from [habitaclia.com](https://www.habitaclia.com/alquiler-madrid.htm) using Python. Below are the key business insights uncovered during the Exploratory Data Analysis (EDA) and the final Machine Learning model performance.

---

## 1. How Features Affect Prices
![Feature Impact](/images/eda_features_impact_on_price.png)

**Overview:** We analyzed how specific amenities influence the monthly rental price distribution.

**High-Value Features:**
* **Elevator:** This is the single most differentiating factor. Apartments with an elevator cost, on average, **+866€/month** more than those without. This often correlates with the building's overall age and quality (modern builds vs. old walk-ups).
* **Air Conditioning:** Showing a **+773€/month** premium, this feature is a strong proxy for renovated or higher-tier listings.

**Low-Value / Neutral Features:**
* **Furnished vs. Unfurnished:** Surprisingly, the gap is minimal (+126€/month). This suggests that "luxury unfurnished" apartments (targeted at long-term tenants) balance out the expensive "fully furnished" temporary rentals in the dataset.
* **Parking:** The impact is moderate (+169€). Many premium central apartments simply cannot offer parking due to historical architecture, yet they remain expensive due to their prime location.

**💡 The "Pool Paradox" (Key Insight):**
The data shows a negative median impact for pools (-140€). This is a classic example of a **Confounding Variable**. Pools are extremely rare in the expensive, dense city center (e.g., Chamberí, Jerónimos) due to a lack of space, but they are very common in the outer, more affordable districts (e.g., Hortaleza, Vallecas). The model isn't learning that "pools lower the value," but rather that "pools are geographically located in cheaper neighborhoods."

---

## 2. Price per m² by Neighborhood
![Neighborhood Prices](/images/eda_price_by_neighborhood.png)

**Overview:** This visualization breaks down the specific cost of living (€/m²) across different neighborhoods, filtering only those with sufficient data points (n >= 3) to ensure statistical relevance.

**The Luxurious Locations (Left Chart):**
* **Jerónimos** tops the list at **38.9 €/m²**, establishing itself as the most exclusive area in our dataset.
* **Trafalgar** (n=32) and **Almagro** (n=35) are the statistical heavyweights. With prices exceeding 31 €/m² and a high volume of listings, these neighborhoods represent the robust "upper-class" standard of the Madrid rental market.

**The Affordability Floor (Right Chart):**
* **Simancas** appears as the most affordable option at **15.4 €/m²**.
* There is a clear cluster of affordable areas (Rejas, Ventas, Entrevías) hovering around the 17-18 €/m² mark, providing a consistent baseline for entry-level rentals.

**💡 The "Location Multiplier" Insight:**
There is a **2.5x price gap** between the top (Jerónimos) and the bottom (Simancas). A 100m² apartment could cost 1,500€ in Simancas but 3,900€ in Jerónimos. This confirms that **Location is the strongest underlying predictor** for our machine learning model, overshadowing physical features like pools or furniture. 
*Modeling Strategy:* Given the high cardinality of neighborhoods, we applied Target Encoding to help the algorithm generalize the spatial wealth distribution.

---

## 3. Understanding Variable Relationships
![Pairplot Relationships](/images/eda_pairplot.png)

**Overview:** This pairplot visualizes the relationships between monthly price, surface area (m²), and bedrooms, color-coded by the presence of an elevator (Green = True, Red = False).

* **Price vs. Surface Area (m²):** As expected, there is a strong positive correlation between size and price. Notice the **"Elevator Gap"**: green points generally float above the red points for the exact same square footage, confirming the heavy premium placed on accessibility.
* **The "Walk-up" Niche (No Elevator):** Apartments without elevators (Red) are tightly clustered in the lower-left corner: smaller (<100m²), fewer bedrooms, and cheaper (<2,000€). This represents a specific market segment: older buildings in less modernized areas.
* **Bedrooms vs. Price:** The relationship is highly dispersed. A 2-bedroom apartment can cost anywhere from 1,000€ to 4,000€, indicating that bedroom count alone is a weak predictor unless combined with m² and location.

---

## 4. NLP: How Words Affect Prices
![NLP Word Importance](/images/eda_nlp_words_importance.png)

**Overview:** We performed a keyword analysis on the listing descriptions to determine the monetary impact of specific terms. The baseline is the market median price (~2,100€). 

**The "Luxury" Signal (High Impact):**
* **"Lujo" (Luxury):** The strongest textual predictor in the entire dataset. Listings containing this word command a staggering **+1,100€ premium** over the median. Landlords do not use this word lightly; it strongly correlates with high-end assets.
* **"Ático" (Penthouse) & "Terraza" (Terrace):** Outdoor space is highly valued, adding +335€ and +200€ respectively.

**The "Budget" Indicators (Negative Impact):**
* **"Estudio" (Studio):** Defines the bottom of the market with a **-1,087€ discount**.
* **"Sin Ascensor" (No Elevator) & "Bajo" (Ground Floor):** Critical value destroyers, penalizing the price by -700€ and -600€ due to accessibility, privacy, and natural light concerns.

**💡 The "Interior" Paradox (Simpson's Paradox):**
Surprisingly, the word **"Interior"** is associated with a **positive premium (+185€)**, while **"Exterior"** and **"Luminoso" (Bright)** show discounts (-350€ / -300€). 
*Business Interpretation:* High-end apartments in the most expensive neighborhoods (e.g., Barrio de Salamanca) often have "interior" units overlooking massive, quiet courtyards (*patios de manzana*), retaining their premium pricing. Conversely, "Exterior" and "Luminoso" are generic marketing buzzwords heavily overused to sell average apartments in peripheral districts, dragging their statistical average down.

---

## 5. Final Result: Model Performance (Reality vs. Prediction)
![Reality vs Prediction](/images/reality_prediction.png)

**Overview:** After training a Gradient Boosting Regressor (optimized via Hyperparameter Tuning), this scatter plot evaluates the model's accuracy on unseen data. The red dashed line represents perfect predictions.

* **The "Sweet Spot" (Standard Market):** The model is highly accurate for rentals between 800€ and 3,000€/month. The blue dots tightly hug the red line, proving the AI is a highly reliable automated appraiser for the vast majority of the Madrid population.
* **The Luxury Variance:** For properties above 4,000€/month, the model becomes conservative and tends to underpredict (e.g., predicting 4,000€ for an 8,000€ asset). 

💡 **Strategic Takeaway:** The model successfully learned the core dynamics of the market. The divergence in the ultra-luxury segment is expected, as properties in that tier are driven by features not present in standard datasets (e.g., historical significance, designer renovations, specific panoramic views). The recommendation is to automate standard appraisals with this AI, and route >4,000€ assets to a human expert.