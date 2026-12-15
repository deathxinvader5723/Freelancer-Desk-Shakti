from db import get_connection 
from error_handler import error_handler

'''Template function
--------- SELECT FUNCTION -------------

def function_name():
    connect = None
    cur = None
    query = """  """
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query)
        result = cur.fetchone()[0]  # Used to extract single value from tuple
        return result
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()
--------------------------------
    ----transaction function----

def function_name():
    connect = None
    cur = None
    query=""" """
    value = ()
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query,value)
        connect.commit()
        print("Success Message!")
        return True
    except Exception as e:
        if connect is not None:     #to rollback any changes made by failed query
            connect.rollback()
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()


'''


#projects page functions


def project_total():
    connect = None
    cur = None

    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute("SELECT COUNT(*) FROM projects;")
        result = int(cur.fetchone()[0])
        return result
    
    except Exception as e:
        error_handler(e)
        print(f"error is -- {e}")

    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def project_pending():
    connect = None
    cur = None
    
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute("SELECT COUNT(*) FROM projects WHERE project_status = 'Pending'")       
        result = int (cur.fetchone()[0])
        return result
    
    except Exception as e:
        error_handler(e)
        print(f"error is -- {e}")

    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def project_in_progress():
    connect = None
    cur = None

    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute("SELECT COUNT(*) FROM projects WHERE project_status = 'In Progress'")       
        result = int (cur.fetchone()[0])
        return result
    
    except Exception as e:
        error_handler(e)
        print(f"error is -- {e}")

    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def project_near_deadline():
    connect = None
    cur = None
    query=(
        '''SELECT project_id ,project_name, 
            (SELECT GROUP_CONCAT(skill_name SEPARATOR ', ') 
            FROM projects_skills 
            JOIN skills ON skills.skill_id = projects_skills.skill_id 
            WHERE projects_skills.project_id = projects.project_id ) AS projectskill,
            clients.client_name, project_deadline, project_status, project_budget
            FROM projects 
            JOIN clients ON projects.client_id = clients.client_id
            WHERE project_status IN ('In Progress','Pending')
            AND project_deadline >= DATE_SUB(curdate(), interval 7 day) 
            AND project_deadline <= date_add(curdate(), interval 7 day) 
            ORDER BY project_deadline ASC;
            '''
    )
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query)
        result = cur.fetchall()  
        return result
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def all_projects():
    connect = None
    cur = None
    query = ('''
            SELECT project_id, project_name,clients.client_name,project_status, project_budget,
            COALESCE((SELECT sum(amount) FROM payments WHERE payments.project_id=projects.project_id),0) AS recieved 
            FROM projects 
            JOIN clients ON projects.client_id = clients.client_id
            ORDER BY project_startdate DESC;
            '''

    )
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query)
        result = cur.fetchall()  
        return result       #list of tuples
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def fetch_project_details(project_id):
    connect = None
    cur = None
    query = '''SELECT project_name, project_desc, client_id, project_status, 
            project_startdate,project_deadline, project_budget,
            (select group_concat(skill_id separator ',') from projects_skills where project_id = %s) as selected_skills
            FROM projects
            where project_id = %s''' #returns selected skills as a string, convert before use
    
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query, (project_id,project_id))
        result = cur.fetchone()
        return result       #returns one tuple
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def new_project(project_name,project_desc,client_id,project_status,project_startdate,project_deadline,project_budget,selected_skills):
    connect = None
    cur = None
    query=('''INSERT INTO projects 
            (project_name,project_desc,client_id,project_status,project_startdate,project_deadline,project_budget)
            VALUES
            (%s,%s,%s,%s,%s,%s,%s);''')
    values=(project_name,project_desc,client_id,project_status,project_startdate,project_deadline,project_budget)

    query2 = ('''
            INSERT INTO projects_skills (project_id, skill_id)
            VALUES(%s,%s)
            '''

    )
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query,values)
        
        new_project_id = cur.lastrowid

        #takes a list of skill_id for selected skills and pair them with current project and insert the pairs in projects_skills for relation
        for skills in selected_skills:              
            cur.execute(query2,(new_project_id,skills))
        connect.commit()                   #commiit the changes
        return True           #returns last row id to use it in projects_skills table to relate with skills
    except Exception as e:
        if connect is not None:        #to rollback any changes made by failed query
            connect.rollback()
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def update_project(project_name, project_desc, client_id, project_status, project_startdate, project_deadline, project_budget, project_id, selected_skills):
    connect = None     #here selected_skills is list type containing skill_id of selected skills'
    cur = None
    query=('''UPDATE projects 
            SET project_name = %s , project_desc = %s , client_id = %s , project_status = %s ,
            project_startdate = %s , project_deadline = %s , project_budget = %s 
            WHERE project_id = %s''')
    values=(project_name,project_desc,client_id,project_status,project_startdate,project_deadline,project_budget,project_id)
    query2 = ('''DELETE FROM projects_skills
            WHERE project_id = %s''')
    query3 =( '''
            INSERT INTO projects_skills (project_id ,skill_id)
            values (%s, %s)
            
            ''')
    
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query,values)
        cur.execute(query2,(project_id,))
        

        #takes a list of skill_id for selected skills and pair them with current project and insert the pairs in projects_skills for relation
        for skills in selected_skills:              
            cur.execute(query3,(project_id,skills))
        connect.commit()                   #commiit the changes
        print("updated!!")
        return True          #returns true if it all succeeds
        
        
    except Exception as e:
        if connect is not None:        #to rollback any changes made by failed query
            connect.rollback()
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def delete_project(project_id):
    connect = None
    cur = None
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute("DELETE FROM projects WHERE project_id = %s",(project_id,))
        connect.commit()                   #commiit the changes
        return True  
    except Exception as e:
        if connect is not None:
            connect.rollback()
        error_handler(e)
        print(f"Error: {e}")
        return False
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()


#Clients table....


def fetch_clients():

    connect = None
    cur = None
    query = '''SELECT client_id, client_name FROM clients'''
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query)
        result = cur.fetchall()  
        return result
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def total_clients():
    connect = None
    cur = None
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute("SELECT COUNT(DISTINCT client_id) AS total_clients FROM clients;")
        result = cur.fetchone()[0]
        return result
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def engaged_clients():
    connect = None
    cur = None
    query = """SELECT COUNT(DISTINCT client_id) AS engaged_clients 
            FROM projects WHERE project_status IN ('In Progress');
            """
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query)
        result = cur.fetchone()[0]
        return result
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def client_name(client_id):
    connect = None
    cur = None
    query = "SELECT client_name FROM clients WHERE client_id = %s"
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query,(client_id,))
        result = cur.fetchone()[0]  # Used to extract single value from tuple
        return result
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()
# ^ used in payment table in clientwise payment outstanding popup
def all_clients():
    connect = None
    cur = None
    query = """SELECT clients.client_id, client_name, company, email, 
        (SELECT project_name FROM projects 
        WHERE projects.client_id = clients.client_id
        ORDER BY project_startdate DESC LIMIT 1) AS latest_project
        FROM clients 
        ORDER BY (SELECT project_startdate FROM projects
            WHERE projects.client_id = clients.client_id
            ORDER BY project_startdate DESC LIMIT 1) DESC;"""
    #LIMIT 1 allows 1 topmost row of all results
    #LEFT JOIN ensures a client without any projects also appears with project column null 
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query)
        result = cur.fetchall()
        return result
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def fetch_client_details(client_id):
    connect = None
    cur = None
    query = """SELECT client_name, client_desc, company, email,phone 
            FROM clients
            WHERE client_id = %s """
    value = client_id
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query,(value,))
        result = cur.fetchone()
        return result
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def new_client(client_name, client_desc, company, email, phone):
    connect = None
    cur = None
    query ="""insert into clients 
        (client_name, client_desc,company,email,phone)
        values(%s,%s,%s,%s,%s) """
    value =(client_name, client_desc,company,email,phone)
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query,value)
        connect.commit()
        print("Client Added!")
        return True
    except Exception as e:
        if connect is not None:
            connect.rollback()
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def update_client(client_id, client_name, client_desc, company, email,phone ):
    connect = None
    cur = None
    query="""update clients
            set client_name = %s, client_desc= %s , 
            company= %s , email= %s ,phone= %s 
            where client_id = %s """
    value = ( client_name, client_desc, company, email,phone,client_id )
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query,value)
        connect.commit()
        print("Client Updated!")
        return True
    except Exception as e:
        if connect is not None:
            connect.rollback()
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def delete_client(client_id):
    connect = None
    cur = None
    query1 = "select project_id from projects where client_id =%s"
    query2 = "delete from clients where client_id =%s"
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query1,(client_id,))
        if  cur.fetchone() is None:
            cur.execute(query2,(client_id,))
            connect.commit()
            print("Client deleted!")
            return True    
        else:
            print("Clients relates to some project")
            return False
            
    except Exception as e:
        if connect is not None:
            connect.rollback()
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()


#Payments table...


def payment_this_month():
    connect = None
    cur = None
    query = """SELECT COALESCE(SUM(amount), 0) FROM payments
            WHERE MONTH(payment_date) = MONTH(CURDATE())
            AND YEAR(payment_date) = YEAR(CURDATE());"""
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query)
        result = cur.fetchone()[0]  
        return result
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def payment_total():
    connect = None
    cur = None
    query = """ SELECT COALESCE(SUM(amount), 0) FROM payments """
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query)
        result = cur.fetchone()[0]  # Used to extract single value from tuple
        return result
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def payment_outstanding ():
    connect = None
    cur = None
    query = """SELECT 
        (SELECT COALESCE(SUM(projects.project_budget),0) FROM projects)
        - (SELECT COALESCE(SUM(payments.amount),0) FROM payments) AS total_outstanding;  """
#total outstanding amount by direct sum and sub of alll amount and all paymentsss
    
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query)
        result = cur.fetchone()[0]  # Used to extract single value from tuple
        return result
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def payment_outstanding_clientwise():
    #returns client_id, client_name, outstanding amount

    connect = None
    cur = None
    query = """
    SELECT clients.client_id, clients.client_name,
        (SELECT SUM(projects.project_budget -
                    COALESCE((SELECT SUM(payments.amount) 
                    FROM payments
                    WHERE payments.project_id = projects.project_id
                    ),0)
                    )
        FROM projects
        WHERE projects.client_id = clients.client_id
        GROUP BY clients.client_id
        )
        AS outstanding
    FROM clients
    HAVING outstanding > 0
    ORDER BY outstanding DESC;  """

    # COALESCE(value,x) return x if value is null otherwise value
    #HAVING is checked after all statements, that is needed, direct verification with WHERE clause, 
        #the WHERE doesnt kjnow those columns yet because GROUP BY hadnt worked whi8le then...
    #returns client_id, client_name, outstanding amount
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query)
        result = cur.fetchall()
        return result
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def payment_outstanding_projectwise_perclient(client_id):
    connect = None
    cur = None
    query = """
    SELECT  projects.project_id, projects.project_name,
    projects.project_budget - COALESCE(SUM(amount),0) AS outstanding 
    FROM projects 
    LEFT JOIN payments
    ON projects.project_id = payments.project_id
    where projects.client_id = %s
    GROUP BY projects.project_id
    HAVING outstanding>0    
ORDER BY outstanding DESC;
      """
    # COALESCE(value,x) return x if value is null otherwise value
    #HAVING is checked after all statements, that is needed, direct verification with WHERE clause, 
    # the WHERE doesnt kjnow those columns yet because GROUP BY hadnt worked whi8le then...

    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query,(client_id,))
        result = cur.fetchall()
        return result
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def all_payments():
    connect = None
    cur = None
    query = """ 
    SELECT payment_id, projects.project_name, payment_date, amount
    FROM payments
    JOIN projects 
    ON projects.project_id = payments.project_id
    ORDER BY payment_date DESC; """
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query)
        result = cur.fetchall()  
        return result
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def fetch_payment_details(payment_id):
    connect = None
    cur = None
    query = """SELECT project_id, payment_date, amount, payment_desc
        FROM payments WHERE payment_id =%s"""
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query,(payment_id,))
        result = cur.fetchone()
        return result
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def new_payment(project_id, payment_date, amount, payment_desc):
    connect = None
    cur = None
    query1="""SELECT 
        projects.project_budget - COALESCE(SUM(amount),0)  AS outstanding 
        FROM projects 
        LEFT JOIN payments
        ON projects.project_id = payments.project_id
        where projects.project_id = %s; """
    #to check if entered amount doesnt exceeds the totalpayments>project budget
    #if amount is acceptable, following insert query executes...
    query2 = """INSERT INTO payments 
        (project_id, payment_date, amount, payment_desc)
        values(%s,%s,%s,%s);"""
    value2 = (project_id, payment_date, amount, payment_desc) 
    
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query1,(project_id,))
        outstanding = cur.fetchone()[0]
        if int(amount) <= int(outstanding) and int(amount) > 0:
            cur.execute(query2,value2)
            connect.commit()
            print("Success Message!")
            return (True,"Entry saved..")    
        else:
            print("Invalid Amount OR total payment exceeds Project Budget!!")
            return (False,"Invalid Amount OR total payment exceeds Project Budget!!")
    except Exception as e:
        if connect is not None:   
            connect.rollback()
        error_handler(e)
        print(f"Error: {e}")
        return (False,"Query Failed")
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()
# ^ returns tuple (True/False,"Display Message")

def update_payment(payment_id, project_id, payment_date, amount, payment_desc):
    connect = None
    cur = None
    query1="""SELECT 
        projects.project_budget - COALESCE(SUM(amount),0)  AS outstanding 
        FROM projects 
        LEFT JOIN payments
        ON projects.project_id = payments.project_id
        AND payment_id != %s
        WHERE projects.project_id = %s ; """
    #to check if entered amount doesnt exceeds the totalpayments>project budget
    #if amount is acceptable, following insert query executes...
    query2 = """UPDATE payments 
        SET project_id= %s , payment_date=%s, 
            amount = %s, payment_desc = %s
        WHERE payment_id = %s"""
    value2 = (project_id, payment_date, amount, payment_desc,payment_id) 
    
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query1,(payment_id,project_id))
        outstanding = cur.fetchone()[0]
        if int(amount) <= int(outstanding) and int(amount) > 0:
            cur.execute(query2,value2)
            connect.commit()
            print("Success Message!")
            return (True,"Entry saved..")
        else:
            print("Invalid Amount OR total payment exceeds Project Budget!!")
            return (False,"Invalid Amount OR total payment exceeds Project Budget!!")
    except Exception as e:
        if connect is not None:   
            connect.rollback()
        error_handler(e)
        print(f"Error: {e}")
        return (False,"Query Failed")
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()
# ^ returns tuple (True/False,"Display Message")

def delete_payment(payment_id):
    connect = None
    cur = None
    query="DELETE FROM payments WHERE payment_id = %s;"
    value = (payment_id,)
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query,value)
        connect.commit()
        print("Payment Deleted")
        return True
    except Exception as e:
        if connect is not None:     #to rollback any changes made by failed query
            connect.rollback()
        error_handler(e)
        print(f"Error: {e}")
        return False
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def dropdown_project_for_new_payment():
    connect = None
    cur = None
    query = """SELECT projects.project_id, clients.client_name, project_name ,
        project_budget - COALESCE(SUM(payments.amount),0)  AS outstanding 
        FROM projects 
        LEFT JOIN payments
        ON projects.project_id = payments.project_id
        JOIN clients
        ON clients.client_id = projects.client_id
        GROUP BY projects.project_id
        HAVING outstanding > 0
        ORDER BY project_startdate;"""
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query)
        output = cur.fetchall()        
        result = [] 
        for i in output:
            option = ""
            for j in i[1:]:
                option += str(j)+" |  " 
            result.append((i[0],option))
        return result
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def dropdown_project_for_update_payment():
    connect = None
    cur = None
    query = """SELECT projects.project_id, clients.client_name, project_name ,
        project_budget - COALESCE(SUM(payments.amount),0)  AS outstanding 
        FROM projects 
        LEFT JOIN payments
        ON projects.project_id = payments.project_id
        JOIN clients
        ON clients.client_id = projects.client_id
        GROUP BY projects.project_id
        ORDER BY project_startdate;"""
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query)
        output = cur.fetchall()        
        result = [] 
        for i in output:
            option = ""
            for j in i[1:]:
                option += str(j)+" |  " 
            result.append((i[0],option))
        return result
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()


#Skills table...


def fetch_skills():
    connect = None
    cur = None
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute("SELECT skill_id, skill_name FROM skills ORDER BY skill_id")
        result = cur.fetchall()
        return result
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def fetch_skills_ndesc():
    connect = None
    cur = None
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute("SELECT skill_id, skill_name, skill_desc FROM skills ORDER BY skill_id")
        result = cur.fetchall()
        return result
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def fetch_skill_details(skill_id):
    connect = None
    cur = None
    query = """ SELECT skill_name, skill_desc FROM skills WHERE skill_id = %s; """
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query,(skill_id,))
        result = cur.fetchone()
        return result
    except Exception as e:
        error_handler(e)
        print(f"Error: {e}")
        return None
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def new_skill(skill_name, skill_desc):
    connect = None
    cur = None
    query="""INSERT INTO skills (skill_name, skill_desc)
            VALUES (%s, %s) """
    value = (skill_name, skill_desc)
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query,value)
        connect.commit()
        print("Skill Added!")
        return True
    except Exception as e:
        if connect is not None:     #to rollback any changes made by failed query
            connect.rollback()
        error_handler(e)
        print(f"Error: {e}")
        return False
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def update_skill(skill_id, skill_name, skill_desc):
    connect = None
    cur = None
    query="""UPDATE skills
            SET skill_name = %s , skill_desc = %s  
            WHERE skill_id = %s; """
    value = (skill_name, skill_desc, skill_id)
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query,value)
        connect.commit()
        print("Skill_updated!")
        return True
    except Exception as e:
        if connect is not None:     #to rollback any changes made by failed query
            connect.rollback()
        error_handler(e)
        print(f"Error: {e}")
        return False
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()

def delete_skill(skill_id):
    connect = None
    cur = None
    query="""DELETE FROM skills
            WHERE skill_id = %s
            AND skill_id NOT IN (
                SELECT skill_id FROM projects_skills
            );"""
    value = (skill_id,)
    try:
        connect = get_connection()
        cur = connect.cursor()
        cur.execute(query,value)
        if cur.rowcount > 0:
            connect.commit()
            print("Skill Deleted!")
            return True
        else:
            connect.rollback()
            print("Failed! Skill is assigned to a project...")
            return False
    except Exception as e:
        if connect is not None:     #to rollback any changes made by failed query
            connect.rollback()
        error_handler(e)
        print(f"Error: {e}")
        return False
    finally:
        if cur is not None:
            cur.close()
        if connect is not None:
            connect.close()
