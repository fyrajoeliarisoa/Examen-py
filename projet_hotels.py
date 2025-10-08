
import pandas as pd


url = 'hotel_booking_data.csv'
hotels = pd.read_csv(url)


hotels.head()
hotels.info()
hotels.shape
hotels.shape[0]


hotels.isnull().sum().sort_values(ascending=False)
hotels.isnull().sum().idxmax(), hotels.isnull().sum().max()


hotels = hotels.drop(columns='company')


hotels['country'].value_counts().head(5)

é
hotels.loc[hotels['adr'].idxmax(), ['name','adr']]


hotels['adr'].mean()


((hotels['stays_in_weekend_nights'] + hotels['stays_in_week_nights']).mean()).round(2)


((hotels['adr'] * (hotels['stays_in_weekend_nights'] + hotels['stays_in_week_nights'])).mean()).round(2)


hotels.loc[hotels['total_of_special_requests'] == 5, ['name', 'email']]


hotels['arrival_date_day_of_month'].between(1, 15).sum()


pd.to_datetime(
    hotels['arrival_date_year'].astype(str) + ' ' +
    hotels['arrival_date_month'].astype(str) + ' ' +
    hotels['arrival_date_day_of_month'].astype(str),
    format='%Y %B %d',
    errors='coerce'
).dt.day_name().value_counts()


hotels['phone-number'].astype(str).str[:3].value_counts().head(3)
