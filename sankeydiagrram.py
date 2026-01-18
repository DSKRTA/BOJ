import pandas as pd
import plotly.graph_objects as go
from plotly.offline import plot

# Assuming the data is loaded into a DataFrame named 'df'
df = pd.read_csv(r"C:\Users\hkkim\OneDrive\바탕 화면\정보디자인데이터\cosmos.csv") # You would run this line if starting fresh
# Assuming your DataFrame 'df' is loaded from 'cosmos.csv'

flow_cols = ['ProcessingTime', 'Participation', 'Consensus']
df_sankey = df.copy()

# Dictionary to hold the informative display labels (min/max range) for each group/status/type
node_display_labels_map = {}

# 1. Prepare Type Data (First Stage)
type_col = 'type'
type_group_name = 'Type_Group'

type_counts = df_sankey[type_col].value_counts()
top_types = type_counts.nlargest(5).index.tolist()

df_sankey[type_group_name] = df_sankey[type_col].apply(lambda x: x if x in top_types else '.etc').astype('object')
type_groups = sorted(df_sankey[type_group_name].unique())

for group in type_groups:
    node_display_labels_map[group] = group

# 2. Prepare Status Data
status_col = 'status'
status_group_name = f'{status_col}_Group'

df_sankey[status_group_name] = df_sankey[status_col].astype('object')
status_groups = sorted(df_sankey[status_group_name].unique())

for status in status_groups:
    node_display_labels_map[status] = status

# 3. Prepare Numerical Data
for col in flow_cols:
    group_name = f'{col}_Group'
    
    qcut_result = pd.qcut(df_sankey[col], q=4, labels=False, duplicates='drop')
    
    df_sankey[group_name] = qcut_result.astype('object') 
    
    unique_int_groups = sorted(qcut_result.unique())
    
    for i in unique_int_groups:
        group_values = df_sankey.loc[qcut_result == i, col]
        low = group_values.min()
        high = group_values.max()
        
        if low >= 1000 or high >= 1000:
            low_str = f'{int(round(low)):,}'
            high_str = f'{int(round(high)):,}'
        else:
            low_str = f'{low:.4f}'
            high_str = f'{high:.4f}'

        simple_label = f'{col}_G{i+1}'
        display_label = f'{col} G{i+1} ({low_str} - {high_str})'
        
        df_sankey.loc[df_sankey[group_name] == i, group_name] = simple_label
        
        node_display_labels_map[simple_label] = display_label

# 4. Define Links (Flows)
link0_data = df_sankey.groupby([type_group_name, status_group_name]).size().reset_index(name='FlowCount')
link0_data.columns = ['Source', 'Target', 'Value']

link1_data = df_sankey.groupby([status_group_name, f'{flow_cols[0]}_Group']).size().reset_index(name='FlowCount')
link1_data.columns = ['Source', 'Target', 'Value']

link2_data = df_sankey.groupby([f'{flow_cols[0]}_Group', f'{flow_cols[1]}_Group']).size().reset_index(name='FlowCount')
link2_data.columns = ['Source', 'Target', 'Value']

link3_data = df_sankey.groupby([f'{flow_cols[1]}_Group', f'{flow_cols[2]}_Group']).size().reset_index(name='FlowCount')
link3_data.columns = ['Source', 'Target', 'Value']

all_links = pd.concat([link0_data, link1_data, link2_data, link3_data])

# 5 & 6. Define Nodes and Mapping
unique_nodes = pd.Series(pd.concat([all_links['Source'], all_links['Target']])).unique()
node_to_index = {node: i for i, node in enumerate(unique_nodes)}

display_node_labels = [node_display_labels_map[node] for node in unique_nodes]

# --- FIX: Moved this section BEFORE figure creation ---
# 7. Prepare data for Plotly Sankey 
sankey_links = {
    'source': [node_to_index[s] for s in all_links['Source']],
    'target': [node_to_index[t] for t in all_links['Target']],
    'value': all_links['Value']
}
# --------------------------------------------------------

# 8. Create and save the Sankey diagram
fig = go.Figure(data=[go.Sankey(
    node=dict(
        pad=15,
        thickness=20,
        line=dict(color="black", width=0.5),
        label=display_node_labels,
    ),
    link=dict(
        source=sankey_links['source'],
        target=sankey_links['target'],
        value=sankey_links['value']
    )
)])

fig.update_layout(title_text="Expanded Sequential Sankey Diagram: Type -> Status -> ProcessingTime -> Participation -> Consensus", font_size=10)

new_file_name = 'sankey_type_top5_expanded_sequential_diagram.html'
fig.write_html(new_file_name)