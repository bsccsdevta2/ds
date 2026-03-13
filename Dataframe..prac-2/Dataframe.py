import pandas as pd
a_list = '[[["fruit","apple"],["size","meduim"],["colour","red"]]]'
data_list = eval(a_list)[0]
data= pd.DataFrame(data_list, columns=["key","value"]).set_index('key').T
print(data)
