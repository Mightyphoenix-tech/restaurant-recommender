import pandas as pd

def load_ratings_data(filepath):
    
    """This fuction read a CSV file containing the restaurant ratings and return it as a Dataframe"""

    data = pd.read_csv(filepath)

    return data

def create_user_item_matrix(data):
    
    """
    Convert raw data into a User-Item matrix.
    rows = users, columns = Restaurant, values = ratings
    index='userID' means user become rows
    columns='placeID' mean restaurant become columns
    values= 'rating' means the intersection of the user and restaurant holds the ratings
    """

    ratings_matrix = data.pivot_table(index='userID', columns='placeID', values= 'rating')

    return ratings_matrix

if __name__ == "__main__":
    # Define the path to our dataset
    file_path =  "data/rating_final.csv"

    # Call our function to load the data
    print("Loading data...")
    raw_data = load_ratings_data(file_path)

    # Print the first 5 rows to see what it looks like
    print("Here is the first 5 rows of the dataset:")
    print(raw_data.head())

    # Create the user-items matrix
    print("\nCreating User-Item Matrix...")
    matrix = create_user_item_matrix(raw_data)

    # Print the shape (Rows, columns)
    print(f"Matrix shape: {matrix.shape}")

    print("Data module loaded successfully!")
    print("Ready to process restaurant data.")
