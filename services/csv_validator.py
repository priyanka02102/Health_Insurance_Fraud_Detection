
import pandas as pd
from pandas.errors import EmptyDataError, ParserError


def validate_csv(file):

    try:
        df = pd.read_csv(file)

        if df.empty:
            return None, "CSV file is empty"

        if len(df.columns) == 0:
            return None, "CSV has no columns"

        return df, None

    except EmptyDataError:
        return None, "CSV file is empty"

    except ParserError:
        return None, "Invalid CSV format"

    except UnicodeDecodeError:
        return None, "Unsupported file encoding"
