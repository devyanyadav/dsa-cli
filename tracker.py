import argparse 
from database import delete, filter_solved, save,check_name,init_db,filter_by_date,total
from database import filter_by_difficulty,filter_by_topic,show_topic,show_difficulty,id_search, update,id_check
from datetime import date


init_db()

#------ argument parser -------------
parser = argparse.ArgumentParser(prog="""dsa-cli""")


#adding problems 
parser.add_argument('--track',help="helps you access the track problems feature",action='store_true')
parser.add_argument('--name','--nm', help="save the name of the problem")
parser.add_argument('--topic',help='topic of the problem',default="general",nargs='?')
parser.add_argument('--complexity','--comp',help='time complexity',default="unknown",nargs='?')
parser.add_argument("--difficulty",'--diff',help="the difficulty of the problem",default="medium",nargs='?',choices=["easy","medium","hard"])
parser.add_argument("--solved","--sol",help="it saves the problem as solved or not. Defaults to solved",default=1,nargs='?')
parser.add_argument("--id",help="fetches you the id of each problem along with its name",action="store_true")


#update and delete 
parser.add_argument("--update",help="updates you unsolved problem to solved. Pass the id of the problem to update",type=int)
parser.add_argument("--delete",help="deletes a problem. Pass the id of the problem to delete it ",type=int)

#stats 
parser.add_argument("--stats",help="helps you access the stats feature",action="store_true")

parser.add_argument("--show",help="shows you all the problems you have saved so far. defaults to last 30 days"
                    ,default=None,nargs='?',const=90)
parser.add_argument("--show_topic",help="shows you the number of problems of each topic",action='store_true')
parser.add_argument("--show_difficulty",help="shows you the number of problems of each difficulty",action="store_true")
parser.add_argument("--filter_difficulty",help="filters the problems based on difficulty",choices=["easy","medium","hard"])
parser.add_argument("--filter_topic",help="filters the problems based on topic")
parser.add_argument("--filter_solved",help="gives you all the problems which you have solved or not solved. Depends on your argument",nargs="?",const="solved")
parser.add_argument("--total",help="gives you the total number of problems you have 'solved','not_solved' and 'all'. it defaults to solved "
                    ,default=None,nargs='?',const="solved",choices=["solved","not_solved","all"])





args = parser.parse_args()




#-----------commmands ------------

# all tracking features 


#add problems 
if args.name is None and args.track :
    print("Error: please provide a problem name")
    
today = str(date.today())

if args.track and args.name :
    if check_name(args.name):
        print("You have already logged this problem.") 
    else : 
        save(args.name,today,args.topic,args.complexity,args.difficulty,args.solved)
        print("Saved !")

#show id with name 
if args.id :
    problems = id_search() 
    for p in problems : 
        print(f"{p[0]} | {p[1]}")

#update problems 
if args.update: 
    if id_check(args.update) :
        update(args.update)
        print("updated !")
    else : 
         print("Error : please provide the id of the problem. you may use the --id argument")

if args.delete : 
    if id_check(args.delete): 
        delete(args.delete) 
        print("deleted") 
    else : 
        print("Error : please provide the id of the problem. you may use the --id argument")


#stats


# all show features 
if args.stats and args.show : 
    problems = filter_by_date(args.show)
    for p in problems : 
        print(f"{p[0]} | {p[1]} | {p[3]} | {p[4]} | {p[5]} | {p[2]}")


if args.stats and args.show_topic : 
    problems = show_topic()
    for p in problems : 
        print(f"{p[0]} --> {p[1]}")

if args.stats and args.show_difficulty : 
    problems = show_difficulty()
    for p in problems : 
        print(f"{p[0]} --> {p[1]}")
    

#all filter features 
if args.stats and args.filter_topic : 
    problems = filter_by_topic(args.filter_topic) 
    if problems==0 : 
        print(0)
    else : 
        for p in problems : 
            print(f"{p[0]} | {p[1]} | {p[2]} | {p[3]} | {p[4]}")

if args.stats and args.filter_difficulty : 
    problems = filter_by_difficulty(args.filter_difficulty)
    if problems == 0 : 
        print(0)
    else : 
        for p in problems : 
            print(f"{p[0]} | {p[1]} | {p[2]} | {p[3]} | {p[4]}")

if args.stats and args.filter_solved : 
    if args.filter_solved == "solved" : 
        problems = filter_solved(1)
        for p in problems : 
            print(f"{p[0]} | {p[1]} | {p[2]} | {p[3]} | {p[4]}")
    elif args.filter_solved == "not_solved" : 
        problems = filter_solved(0)
        for p in problems : 
            print(f"{p[0]} | {p[1]} | {p[2]} | {p[3]} | {p[4]}")
    else : 
        print("0")



# total feature 
if args.stats and args.total : 
    print(total(args.total))


