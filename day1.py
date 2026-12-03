import pandas as pd

if __name__ == '__main__':
    ids = pd.read_csv('day1_id_list.txt', header=None)
    ids.columns = ['id']

    ids = ids.groupby('id').size().reset_index(name='count').sort_values(by='count', ascending=False)
    print(ids.head())

    # multiply the top 3
    top_3 = ids.nlargest(3, 'count')
    result_largest = top_3['id'].prod()
    print(f"{result_largest=}")

    # multiply the bottom 3
    bottom_3 = ids.nsmallest(3, 'count')
    result_bottom = bottom_3['id'].prod()
    print(f"{result_bottom=}")
    # id_list = ids['id'].tolist()
