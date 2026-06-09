import requests
import pandas as pd


# FETCH COMPETITIONS DATA
def fetch_competitions_data():
   url = "https://api.sportradar.com/tennis/trial/v3/en/competitions.json"
   headers = {
    "accept": "application/json",
    "x-api-key": "CsdduaQJlg0xfYFblcYs9UNnM20jLvmUjSUX5rKH"
}

   response = requests.get(url, headers=headers)
   Data = response.json()
   competitions = Data.get('competitions', [])

   competitions_list=[]
   category_list=[]

   for i in competitions:
    competitions_list.append({
        'competitions_id':i['id'],
        'competitions_name':i['name'],
        'competitions_type':i['type'],
        'parent_id':i.get('parent_id'),
        'competitions_gender':i['gender'],
        'category_id':i['category']['id']
    })
    category_list.append({
        'category_id':i['category']['id'],
        'category_name':i['category']['name']
    })

    competitions_df=pd.DataFrame(competitions_list)
    category_df=pd.DataFrame(category_list)

    category_df=category_df.drop_duplicates()
    competitions_df=competitions_df.drop_duplicates()

    competitions_df.fillna(0, inplace=True)
 
    return competitions_df, category_df
   
   # FETCH COMPLEXES & VENUES
def fetch_complexes_data():
    url = "https://api.sportradar.com/tennis/trial/v3/en/complexes.json"

    headers = {
    "accept": "application/json",
    "x-api-key": "CsdduaQJlg0xfYFblcYs9UNnM20jLvmUjSUX5rKH"
}
    response = requests.get(url, headers=headers)
    Data = response.json()
    complexes = Data.get('complexes', [])

    complexes_list=[]
    venues_list = []

    for i in complexes:
        complexes_list.append({
            'complexes_id':i['id'],
            'complexes_name':i['name']
        })

    for venue in i["venues"]:
        venues_list.append({
            "venue_id": venue["id"],
            "venue_name": venue["name"],
            "city_name": venue["city_name"],
            "country_name": venue["country_name"],
            "country_code": venue["country_code"],
            "timezone": venue["timezone"],
            "complexes_id": venue.get("complexes",{}).get("complexes_id")
        })
    complexes_df=pd.DataFrame(complexes_list)
    venues_df=pd.DataFrame(venues_list)

    complexes_df=complexes_df.drop_duplicates()
    venues_df=venues_df.drop_duplicates()
   
    return complexes_df, venues_df

# FETCH RANKINGS & COMPETITORS
def fetch_rankings_data():
    url = "https://api.sportradar.com/tennis/trial/v3/en/double_competitors_rankings.json"
    headers = {
    "accept": "application/json",
    "x-api-key": "CsdduaQJlg0xfYFblcYs9UNnM20jLvmUjSUX5rKH"
}
    
    response = requests.get(url, headers=headers)
    Data = response.json()
    
    ranking_list = []
    competitors_list=[]

    for ranking in Data.get('rankings',[]):
        comp_list=ranking.get('competitor_rankings',[])
        for comp in comp_list:
            competitor=comp.get('competitor',{})
     
            ranking_list.append({
                'rank': comp.get('rank'),
                'movement': comp.get('movement'),
                'points': comp.get('points'),
                'competitions_played': comp.get('competitions_played'),
                'competitor_id': competitor.get('id')
            })

            competitors_list.append({
                'competitor_id': competitor.get('id'),
                'name': competitor.get('name'),
                'country': competitor.get('country'),
                'country_code': competitor.get('country_code'),
                'abbreviation': competitor.get('abbreviation')
            })

    rankings_df=pd.DataFrame(ranking_list)
    compdf=pd.DataFrame(competitors_list)

    ranking_df = ranking_df.drop_duplicates()
    compdf = compdf.drop_duplicates()

    compdf.fillna('UNKNOWN', inplace=True)
    return ranking_df, compdf
