from src.tools.tools import web_search, scrape_url #this will import this websearch tool we created
#web_search("Latest news on use of agents in AI")
#commented above to get following

#output = web_search("Latest news on use of agents in AI")
# print(output) #results are displayed in terminal after you run python main.py in termindal

#Imp: make sure you save the code files before executing so new changes take effect!!

#testing scrape_url
#results = scrape_url("https://mastra.ai/articles/ai-agents-news")
#print(results) #results are displayed in terminal after you run python main.py in termindal

#how to invoke the tool once tool decorator is used.
#I did get a langemith error probably becasue langchain api has not been set up yet.
#r = web_search.invoke("what is the latest research on using ai for climate change mitigation")
#print(r) 

#another way to commit changes is to go to source control in vs code, enter your message, click on the commit
#then sync changes to github

#we tested our tools work. next step is to create agents. go to file agents.py under agents folder

#after creating pipeline we can test it here

from src.pipelines.pipeline import run_research_pipeline


topic = "The impact of AI on the job market in 2026"
run_research_pipeline(topic)