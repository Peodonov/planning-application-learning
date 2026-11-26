
# Construct a function taking in the relevant rows of the table and returning a cleaned version
# 1.) Taking only Permission Granted and Permission Refused rows
# 2.) Removing duplicate applications in data set
# 3.) Standardizing convention for approval/refusal of housing application

import pandas as pd


def clean_data(df):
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


    # Construct target
    #df["decision"] = df["decision"].isin(approve).astype(int)


    # Remove duplicate applications
    df = df.drop_duplicates(
        subset=["planning_authority", "app_number"]
    )

    #Convert date
    date_format = "%m/%d/%Y %I:%M:%S %p"
    df["received_date"] = pd.to_datetime(
    df["received_date"], format=date_format, errors="coerce").dt.normalize()
    df = df[df["received_date"].dt.year > 2000].copy()


    df["decision_date"] = pd.to_datetime(
    df["decision_date"], format=date_format, errors="coerce").dt.normalize()

    df = df[(df["decision_date"] - df["received_date"]).dt.days > 0].copy()



    # df["received_date"] = pd.to_datetime(df["received_date"],unit="ms",errors="coerce")
    # df["decision_date"] = pd.to_datetime(df["decision_date"],unit="ms",errors="coerce")

    

    return df

