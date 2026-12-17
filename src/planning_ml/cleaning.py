
# Construct a function taking in the relevant rows of the table and returning a cleaned version
# 1.) Taking only Permission Granted and Permission Refused rows
# 2.) Removing duplicate applications in data set
# 3.) Standardizing convention for approval/refusal of housing application

import pandas as pd


def clean_data(df):

    df = df.copy()

    ### Rename columns
    column_names = ['obj_id', 'planning_authority', 'app_number', 'dev_description', 'dev_address',\
                 'dev_postcode', 'itm_easting', 'itm_northing', 'app_status', 'app_type',\
                    'decision', 'land_use_code','area_of_site', 'num_residential_units', 'one_off_house', 'floor_area',\
                          'received_date', 'withdrawn_date', 'decision_date', 'decision_due_date', 'grant_date', 'expiry_date',\
                                  'appeal_reference_number', 'appeal_status', 'appeal_decision', 'appeal_decision_date',\
                                      'appeal_submitted_date', 'fi_request_date', 'fi_rec_date', 'link_app_details',\
                                          'one_off_kpi', 'etl_date', 'site_id', 'shape_area', 'shape_length']

    for i,entry in enumerate(column_names):
        df.rename(columns = {df.columns[i]: entry}, inplace=True)


    
    ### Basic cleaning
    df["app_type"] = df["app_type"].str.strip().str.upper()
    df = df[df["app_type"] == "PERMISSION"].copy()
    df["decision"] = df["decision"].str.strip().str.upper()

    #df["decision"] = df["decision"].str.strip().upper()


    ### Keep outcomes with appropriate permission and turn into a binary variable ###    
    approve = ['CONDITIONAL',
                'CONDITIONAL PERMISSION',
                'GRANT PERMISSION',
                'GRANT WITH CONDITIONS',
                'GRANTED (CONDITIONAL)',
                'GRANTED (UNCONDITIONAL)',
                'UNCONDITIONAL',
                'UNCONDITIONAL PERMISSION',
                'GRANT WITH SOCIAL HOUSING CONDITION',
                'OUTLINE PERMISSION GRANTED',
                'GRANT PERMISSION & GRANT RETENTION',
                'GRANT PERMISSION AND RETENTION PERMISSION',
                'GRANT PERMISSION FOR RETENTION',
                'GRANT RETENTION PERMISSION']
    refuse = ['REFUSED', 'REFUSE PERMISSION', 'REFUSE PERMISSION FOR RETENTION','REFUSE APPROVAL']


    df= df[df["decision"].isin(approve + refuse)].copy()
    df["decision"] = df["decision"].apply(lambda x: 1 if x in approve else 0 if x in refuse else x)


    # Remove duplicate applications
    df = df.drop_duplicates(subset=["planning_authority", "app_number"])

    #Convert date
    date_format = "%m/%d/%Y %I:%M:%S %p"
    df["received_date"] = pd.to_datetime(df["received_date"], format=date_format, errors="coerce").dt.normalize()
    df = df[df["received_date"].dt.year > 2000].copy()
    df["decision_date"] = pd.to_datetime(df["decision_date"], format=date_format, errors="coerce").dt.normalize()

    df = df[(df["decision_date"] - df["received_date"]).dt.days > 0].copy()


    ### sort by received date to ensure chronological order
    df = df.sort_values("received_date", ascending=True).reset_index(drop=True)


    # df["received_date"] = pd.to_datetime(df["received_date"],unit="ms",errors="coerce")
    # df["decision_date"] = pd.to_datetime(df["decision_date"],unit="ms",errors="coerce")

    

    return df

