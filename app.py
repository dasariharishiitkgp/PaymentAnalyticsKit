import streamlit as st
from payment_analytics.synthetic import generate
from payment_analytics.metrics import summarize, decline_breakdown, retry_breakdown

st.set_page_config(page_title='Payment Analytics Kit',layout='wide')
st.title('Payment Analytics Kit')
st.caption('Synthetic data only • descriptive analytics, not a payment decision engine')
count = st.sidebar.slider('Payment intents',100,5000,1000,100)
seed = st.sidebar.number_input('Random seed',value=42,step=1)
data = generate(count,int(seed))
channel = st.sidebar.selectbox('Channel',['All','web','app','recurring'])
if channel != 'All':
    data = data[data.channel == channel]
m = summarize(data)
for col,key,label in zip(st.columns(4),['attempt_approval_rate','first_attempt_approval_rate','eventual_approval_rate','retry_recovery_rate'],['Attempt approval','First attempt approval','Eventual approval','Retry recovery']):
    col.metric(label,f'{m[key]:.1%}')
st.write(f"{m['intents']:,} intents • {m['attempts']:,} attempts")
st.subheader('Decline reasons')
st.bar_chart(decline_breakdown(data).set_index('reason'))
st.subheader('Approval by attempt')
st.dataframe(retry_breakdown(data),hide_index=True)
st.download_button('Export synthetic CSV',data.to_csv(index=False),'synthetic.csv','text/csv')
