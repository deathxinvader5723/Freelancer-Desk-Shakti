import flet as ft
import backend

main_row = None #the row holding sidebar and panel, used as global

page=None
def main(p :ft.Page):
    global page
    page=p
    page.title = "Freelancer Desk"
    page.theme_mode = ft.ThemeMode.DARK
    page.window.maximized=True
    page.window.min_width = 900
    page.window.min_height = 600
    page.padding = 0
    page.add(main_window())

    
#template elements

def cards(top, midfxn, color="white" ):
    mid = str(int(midfxn()))
    content = ft.Column(
                        [ft.Text(str(top), size = 16, color = 'white', weight = ft.FontWeight.BOLD),
                        ft.Text(mid, size = 50,color=color, weight = ft.FontWeight.W_500)], 
                        tight = True,
                        horizontal_alignment=ft.CrossAxisAlignment.START,
                        alignment = ft.MainAxisAlignment.SPACE_AROUND               
                        )
    
    card = ft.Container(content=content,
                        width=200, 
                        #max_width = 200,
                        max_height = 120, 
                        bgcolor = "#242B38",
                        padding=7, 
                        border_radius = 8,
                        expand=True
                        )
    return card

def cards_payment(top, midfxn,color ):
    mid = "$" + format(midfxn(), ",.0f")
    content = ft.Column(
                        [ft.Text(str(top), size = 16, color = 'white', weight = ft.FontWeight.BOLD),
                        ft.Text(str(mid), size = 50,color=color, weight = ft.FontWeight.W_500),], 
                        tight = True,
                        horizontal_alignment=ft.CrossAxisAlignment.START,
                        alignment = ft.MainAxisAlignment.SPACE_AROUND               
                        )
    
    card = ft.Container(content=content,
                        width=280, 
                        max_width = 280,
                        max_height = 120, 
                        bgcolor = "#242B38",
                        padding = ft.Padding.only(left=25, top=10, right=10, bottom=10),
                        border_radius = 8,
                        expand= True
                        )
    return card

def table (column_labels,row_fxn,detailsfxn):
    row_object=row_fxn()
    #row_object includes id as the first element of each tuple
    dt = ft.DataTable(
        bgcolor="#242B38",
        border=ft.Border.all(1, ft.Colors.BLUE_GREY_800),
        border_radius=8,
        heading_row_color="#293B52",
        data_row_min_height=48,
        data_row_max_height =float("inf"),
        expand=True,
        column_spacing=30,

        columns=[
            *[ft.DataColumn(label=ft.Text(label,weight=ft.FontWeight.BOLD))  # * unpacks one list as we get list in list due to the for loop
            for label in column_labels],
            ft.DataColumn(label = ft.Text("Details",weight=ft.FontWeight.BOLD))
        ],

        rows=[
            ft.DataRow(
                cells=[
                    *[ft.DataCell(ft.Text(str(cell_item)))  # * unpacks one list as we get list in list due to the for loop
                    for cell_item in row[1:]  #slices the tuple's first value that is id
                    ], 
                    ft.DataCell(ft.Button(content = ft.Text("Details"), on_click =lambda e, id=row[0]: detailsfxn(id))) #details take the project id, give it to repective functione whichever is needed to given thd accoring to tabel use for ex if project tab;e, it gets the project_id and gives the value to project_details() function defined which uses that id to retrieve the info for that project
                    # e is the click event; id stores this row's ID immediately jab rows ko id bant rahi hoti haii and passes it to details() later on click.
                ])
            for row in row_object
            ]
    )
    return ft.Row(controls=[dt], expand=True) #so that table can expand horizontally


#projects panel


def popup_project_details(project_id):
    details = backend.fetch_project_details(project_id)
    #fetched fields ->  project_name, project_desc, client_id, project_status, 
        #project_startdate,project_deadline, project_budget,selected_skills as string
    selected_skills=details[7].split(',') if details[7] else []
    skills=backend.fetch_skills()
    field_width = 900
    fields = [
        ft.Divider(thickness=0),
        ft.TextField(label = 'PROJECT ID', value = project_id, read_only = True), 
        ft.TextField(label ='Project Name', value = details[0], width = field_width,),  #2
        ft.TextField(label ='Description', value = details[1], width = field_width),    #3
        ft.Dropdown(label ='Client', value = str(details[2]), width = field_width,  #4
                    options = [
                        ft.DropdownOption(key = str(client[0]), text = client [1])
                        for client in backend.fetch_clients()
                    ]),
        ft.Dropdown(label ='Status', value = details[3], width = field_width,   #5
                    options = [
                        ft.DropdownOption(key = 'Pending', text = 'Pending'),
                        ft.DropdownOption(key = 'In Progress', text = 'In Progress'),
                        ft.DropdownOption(key = 'Completed', text = 'Completed'),
                        ft.DropdownOption(key = 'On Hold', text = 'On Hold'),
                        ft.DropdownOption(key = 'Cancelled', text = 'Cancelled')
                    ]),
        ft.TextField(label = "Budget", value = str(details[6]), 
                                        width = field_width, keyboard_type=ft.KeyboardType.NUMBER), #6
        ft.GridView(
            controls= [ft.Checkbox(label=skill[1],value=str(skill[0])in selected_skills, data = skill[0] #7[0]
                                   ,label_position=ft.LabelPosition.RIGHT )
                    for skill in skills
                    #here in value attribute, it checks if given id in selected skills or not
                    ],
                    runs_count=4,
                    child_aspect_ratio=5,
                    spacing=5,
                    run_spacing=5,
                    height=300,
                    ),
        ft.Divider(thickness=0),    
        ft.Row(controls = [
            ft.Column([
                ft.Text("Start Date", weight=ft.FontWeight.W_600),  
                ft.CupertinoDatePicker( value = details[4], width = 300, height = 70,    #10[0][1]
                                        date_picker_mode=ft.CupertinoDatePickerMode.DATE )
            ],
             horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            ft.VerticalDivider(thickness=0),
            ft.Column([
                ft.Text("End Date", weight=ft.FontWeight.W_600),        
                ft.CupertinoDatePicker(value = details[5], width = 300, height =70,    #10[0][4]
                                        date_picker_mode=ft.CupertinoDatePickerMode.DATE )
            ],
             horizontal_alignment=ft.CrossAxisAlignment.CENTER)
            ],
             alignment=ft.MainAxisAlignment.SPACE_EVENLY
        )                           
    ]

    container = ft.Container(
        content = ft.Column(
            controls=fields,
            spacing=12,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            wrap=False,
            scroll=ft.ScrollMode.AUTO   
        ),
        width=field_width,
        padding=10,  
    )

    def save_changes():
           #output fields ->  project_name, project_desc, client_id, project_status, project_startdate,
           #                  project_deadline, project_budget,selected_skills as List format
        
        updated_selected_skills = [check.data for check in fields[7].controls if check.value == True ]
           #skills list by chekin value of each checkbox, whoevers True, his data(skill_id) is taken into list
        changes = [  *[fields[i].value for i in [2,3,4,5]],  
                fields[9].controls[0].controls[1].value,  #for startdate value
                fields[9].controls[2].controls[1].value,  #for enddate value
                fields[6].value, project_id, updated_selected_skills]
           #takes the value from every changed fields by precise indexing and nested indexing of 'fields' list..
        upadte_sucess=backend.update_project(*changes)
        if upadte_sucess ==True:
            page.pop_dialog()
            page.show_dialog(ft.AlertDialog(content = ft.Container(ft.Text("Changes saved!", weight=ft.FontWeight.BOLD,size=20)
                                                                   ,alignment=ft.Alignment.CENTER,height=30),
                                             bgcolor="#15803D"))
            global projects_panel_view
            projects_panel_view = projects_panel()
            main_row.controls[1].content = projects_panel_view  #to refresh the panel by rebuilding it after new values
            page.update()            

    def delete_n_check(project_id):
        delete_sucess = backend.delete_project(project_id)
        if delete_sucess == True:
            page.pop_dialog()
            page.show_dialog(ft.AlertDialog(
                        content = ft.Container(
                            ft.Text("Deleted", weight=ft.FontWeight.BOLD,size=20),
                            alignment=ft.Alignment.CENTER,height=30),
                        bgcolor="#15803D"))
            main_row.controls[1].content = projects_panel() #to refresh the panel by rebuilding it after new values
            page.update()             
        else:
            page.pop_dialog()   
            page.show_dialog(ft.AlertDialog(
                        content = ft.Container(
                            ft.Text("Delete Request Failed...",weight=ft.FontWeight.BOLD,size=20),
                            alignment=ft.Alignment.CENTER,height=30),
                        bgcolor="#B91C1C"))

    def delete_dialog():
        dialog = ft.AlertDialog(
            content=ft.Text("Are You Sure You want to DELETE this Project??",
                            color="#9E6767"),
            bgcolor="#B91C1C",
            actions = [
                ft.TextButton("Cancel", on_click=lambda e:page.pop_dialog()),
                ft.TextButton("Delete!",on_click=lambda e:(page.pop_dialog(), delete_n_check(project_id)))
            ]
        )
        page.show_dialog(dialog)      
        
    dialog = ft.AlertDialog(title = "Project Details", 
                            modal = False, #interaction with bg is enabled, click blank space to close popup
                            content=container,
                            bgcolor= "#202938",
                            actions=[
                                ft.TextButton("Close", on_click = lambda e: page.pop_dialog()),
                                ft.TextButton("Save Edits!", 
                                              on_click= save_changes),
                                ft.TextButton("Delete", on_click= delete_dialog)

                            ],
                            actions_alignment=ft.MainAxisAlignment.CENTER
                            )
    page.show_dialog(dialog)

def popup_new_project():
    skills=backend.fetch_skills()
    field_width = 900
    fields = [
        ft.Divider(thickness=0),
        ft.TextField(label = 'PROJECT ID', read_only = True), 
        ft.TextField(label ='Project Name', width = field_width,),  #2
        ft.TextField(label ='Description', width = field_width),    #3
        ft.Dropdown(label ='Client', width = field_width,  #4
                    options = [
                        ft.DropdownOption(key = str(client[0]), text = client [1])
                        for client in backend.fetch_clients()
                    ]),
        ft.Dropdown(label ='Status', width = field_width,   #5
                    options = [
                        ft.DropdownOption(key = 'Pending', text = 'Pending'),
                        ft.DropdownOption(key = 'In Progress', text = 'In Progress'),
                        ft.DropdownOption(key = 'Completed', text = 'Completed'),
                        ft.DropdownOption(key = 'On Hold', text = 'On Hold'),
                        ft.DropdownOption(key = 'Cancelled', text = 'Cancelled')
                    ]),
        ft.TextField(label = "Budget", width = field_width, keyboard_type=ft.KeyboardType.NUMBER), #6
        ft.GridView(
            controls= [ft.Checkbox(label=skill[1], data = skill[0] #7[0]
                                   ,label_position=ft.LabelPosition.RIGHT )
                    for skill in skills
                    #here in value attribute, it checks if given id in selected skills or not
                    ],
                    runs_count=4,
                    child_aspect_ratio=5,
                    spacing=5,
                    run_spacing=5,
                    height=300,
                    ),
        ft.Divider(thickness=0),    
        ft.Row(controls = [
            ft.Column([
                ft.Text("Start Date", weight=ft.FontWeight.W_600),  
                ft.CupertinoDatePicker(  width = 300, height = 70,    #10[0][1]
                                        date_picker_mode=ft.CupertinoDatePickerMode.DATE )
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            ft.VerticalDivider(thickness=0),
            ft.Column([
                ft.Text("End Date", weight=ft.FontWeight.W_600),        
                ft.CupertinoDatePicker( width = 300, height =70,    #10[0][4]
                                        date_picker_mode=ft.CupertinoDatePickerMode.DATE )
            ],
             horizontal_alignment=ft.CrossAxisAlignment.CENTER)
            ],
             alignment=ft.MainAxisAlignment.SPACE_EVENLY
        )                           
    ]

    container = ft.Container(
        content = ft.Column(
            controls=fields,
            spacing=12,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            wrap=False,
            scroll=ft.ScrollMode.AUTO   
        ),
        width=field_width,
        padding=10,  
    )

    def save_values():
           #output fields ->  project_name, project_desc, client_id, project_status, project_startdate,
           #                  project_deadline, project_budget,selected_skills as List format
        
        updated_selected_skills = [check.data for check in fields[7].controls if check.value == True ]
           #skills list by chekin value of each checkbox, whoevers True, his data(skill_id) is taken into list
        changes = [  *[fields[i].value for i in [2,3,4,5]],  
                fields[9].controls[0].controls[1].value,  #for startdate value
                fields[9].controls[2].controls[1].value,  #for enddate value
                fields[6].value, updated_selected_skills]
           #takes the value from every changed fields by precise indexing and nested indexing of 'fields' list..
        save_sucess=backend.new_project(*changes)
        if save_sucess ==True:
            page.pop_dialog()
            page.show_dialog(ft.AlertDialog(content = ft.Container(ft.Text("Saved!", weight=ft.FontWeight.BOLD,size=20)
                                                                   ,alignment=ft.Alignment.CENTER,height=30),
                                             bgcolor="#15803D"))
            global projects_panel_view
            projects_panel_view = projects_panel()  #to refresh the panel by rebuilding it after new values
            main_row.controls[1].content = projects_panel_view 
            page.update()             
            
        
    dialog = ft.AlertDialog(title = "New Project", 
                            modal = False, #interaction with bg is enabled, click blank space to close popup
                            content=container,
                            bgcolor= "#202938",
                            actions=[
                                ft.TextButton("Close", on_click = lambda e: page.pop_dialog()),
                                ft.TextButton("Save", 
                                              on_click= save_values)

                            ],
                            actions_alignment=ft.MainAxisAlignment.CENTER
                            )
    page.show_dialog(dialog)

def projects_panel():
    row1=ft.Row(controls=[
        
        cards("Ongoing",backend.project_in_progress),
        cards("Total Projects",backend.project_total),
        cards("Due",backend.project_pending)
        ],
    alignment=ft.MainAxisAlignment.SPACE_EVENLY
    )
    row2=ft.Container(ft.Row(controls=[
            ft.Container(ft.Text("ALL PROJECTS", size = 23, color = "#FFFFFF",weight=ft.FontWeight.W_500), alignment=ft.Alignment.CENTER_LEFT),
            ft.OutlinedButton(content=ft.Text("+ New Project"), on_click=popup_new_project)
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            padding=20)
    deadline_columns = ['Project','Skills','Client','Last Date','Status','Budget']
    allproj_columns = ['Project','Client','Status','Budget','Recieved']
    table1= ft.Container(table(deadline_columns, backend.project_near_deadline, popup_project_details),expand=True,alignment=ft.Alignment.CENTER)
    table2= ft.Container(table(allproj_columns, backend.all_projects, popup_project_details),expand=True,alignment=ft.Alignment.CENTER)

    main_column=ft.Column(
        controls=[
            ft.Container(ft.Text("PROJECTS", size = 40, color = "#FFFFFF", weight=ft.FontWeight.W_600), alignment=ft.Alignment.CENTER_LEFT),
            ft.Divider(thickness=0),
            row1,
            ft.Divider(thickness=0),
            ft.Container(ft.Text("CLOSE TO DEADLINE", size = 23, color = "#FFFFFF",weight=ft.FontWeight.W_500), alignment=ft.Alignment.CENTER_LEFT),
            table1,
            ft.Divider(thickness=0),
            row2, #All Projects and new project button
            table2
        ],
        scroll=ft.ScrollMode.AUTO
    )
    
    
    panel=ft.Container(content = main_column, bgcolor = "#171B24", padding = 20, expand = True)
    return panel


#clients panel


def popup_client_details(client_id):
    details = backend.fetch_client_details(client_id)
    #fetched fields ->  client_name, client_desc, company, email,phone
    field_width = 900
    fields = [
        ft.Divider(thickness=0),
        ft.TextField(label = 'CLIENT ID', value = client_id, read_only = True), 
        ft.TextField(label ='Client Name', value = details[0], width = field_width,),  
        ft.TextField(label ='Description', value = details[1], width = field_width), 
        ft.TextField(label ='Company', value = details[2], width = field_width), 
        ft.TextField(label ='Email', value = details[3], width = field_width),    
        ft.TextField(label = "Phone", value = str(details[4]), 
                                        width = field_width, keyboard_type=ft.KeyboardType.NUMBER)
                                   
    ]

    container = ft.Container(
        content = ft.Column(
            controls=fields,
            spacing=12,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            wrap=False,
            scroll=ft.ScrollMode.AUTO   
        ),
        width=field_width,
        padding=10,  
    )

    def save_changes():
           #output fields ->  client_name, client_desc, company, email,phone
        changes = [fields[i].value for i in range(1,6+1)]
        update_sucess=backend.update_client(*changes)
        if update_sucess ==True:
            page.pop_dialog()
            page.show_dialog(ft.AlertDialog(content = ft.Container(ft.Text("Changes saved!", weight=ft.FontWeight.BOLD,size=20)
                                                                   ,alignment=ft.Alignment.CENTER,height=30),
                                             bgcolor="#15803D"))
            global clients_panel_view
            clients_panel_view = clients_panel()
            main_row.controls[1].content = clients_panel_view #to refresh the panel by rebuilding it after new values
            page.update() 

    def check_n_delete():
        delete_sucess=backend.delete_client(client_id)
        if delete_sucess == True:
            page.pop_dialog()
            page.show_dialog(ft.AlertDialog(
                        content = ft.Container(
                            ft.Text("Deleted", weight=ft.FontWeight.BOLD,size=20),
                            alignment=ft.Alignment.CENTER,height=30),
                        bgcolor="#15803D"))
            global clients_panel_view
            clients_panel_view = clients_panel()
            main_row.controls[1].content = clients_panel_view #to refresh the panel by rebuilding it after new values
            page.update()             
        else:
            page.pop_dialog()   
            page.show_dialog(ft.AlertDialog(
                        content = ft.Container(
                            ft.Text("Couldn't Delete, client relates to some project...",weight=ft.FontWeight.BOLD,size=20),
                            alignment=ft.Alignment.CENTER,height=30),
                        bgcolor="#B91C1C"))

    def delete_dialog():
        dialog = ft.AlertDialog(
            content=ft.Text("Are You Sure You want to DELETE this Client??",
                            color="#9E6767"),
            bgcolor="#B91C1C",
            actions = [
                ft.TextButton("Cancel", on_click=lambda e:page.pop_dialog()),
                ft.TextButton("Delete!",on_click=lambda e:(page.pop_dialog(), check_n_delete()))
            ]
        )
        page.show_dialog(dialog)      
        
    dialog = ft.AlertDialog(title = "Client Details", 
                            modal = False, #interaction with bg is enabled, click blank space to close popup
                            content=container,
                            bgcolor= "#202938",
                            actions=[
                                ft.TextButton("Close", on_click = lambda e: page.pop_dialog()),
                                ft.TextButton("Save Edits!", 
                                              on_click= save_changes),
                                ft.TextButton("Delete", on_click= delete_dialog)

                            ],
                            actions_alignment=ft.MainAxisAlignment.CENTER
                            )
    page.show_dialog(dialog)

def popup_new_client():
    field_width = 900
    fields = [
            ft.Divider(thickness=0),
            ft.TextField(label ='Client Name',  width = field_width,),  
            ft.TextField(label ='Description',  width = field_width), 
            ft.TextField(label ='Company',  width = field_width), 
            ft.TextField(label ='Email',  width = field_width),    
            ft.TextField(label = "Phone",width = field_width, keyboard_type=ft.KeyboardType.NUMBER)
        ]


    def save_values():
               #output fields ->  client_name, client_desc, company, email,phone
            values = [fields[i].value for i in range(1,5+1)]
            save_sucess=backend.new_client(*values)
            if save_sucess ==True:
                page.pop_dialog()
                page.show_dialog(ft.AlertDialog(content = ft.Container(ft.Text("Saved!", weight=ft.FontWeight.BOLD,size=20)
                                                                       ,alignment=ft.Alignment.CENTER,height=30),
                                                 bgcolor="#15803D"))
                global clients_panel_view
                clients_panel_view = clients_panel()
                main_row.controls[1].content = clients_panel_view #to refresh the panel by rebuilding it after new values
                page.update() 

    container = ft.Container(
        content = ft.Column(
            controls=fields,
            spacing=12,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            wrap=False,
            scroll=ft.ScrollMode.AUTO   
        ),
        width=field_width,
        padding=10,  
    )    
    dialog = ft.AlertDialog(title = "New Client", 
                            modal = False, #interaction with bg is enabled, click blank space to close popup
                            content=container,
                            bgcolor= "#202938",
                            actions=[
                                ft.TextButton("Close", on_click = lambda e: page.pop_dialog()),
                                ft.TextButton("Save", 
                                              on_click= save_values)

                            ],
                            actions_alignment=ft.MainAxisAlignment.CENTER
                            )
    page.show_dialog(dialog)

def clients_panel():
    row1 = ft.Row(controls=[
                cards("Engaged Clients",backend.engaged_clients),
                cards("Total Clients", backend.total_clients)
                ],
                alignment=ft.MainAxisAlignment.SPACE_EVENLY
    )
    row2=ft.Container(ft.Row(controls=[
                ft.Container(ft.Text("ALL CLIENTS", size = 23, color = "#FFFFFF",weight=ft.FontWeight.W_500), alignment=ft.Alignment.CENTER_LEFT),
                ft.OutlinedButton(content=ft.Text("+ New Client"), on_click=popup_new_client)
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                padding=20)
    client_columns = ['Name','Company','Email','Last Project']
    table1 = ft.Container(table(client_columns,backend.all_clients,popup_client_details),
                          expand=True,
                          alignment=ft.Alignment.CENTER)
    
    main_column = ft.Column(
        controls=[
            ft.Container(ft.Text("CLIENTS", size = 40, color = "#FFFFFF", weight=ft.FontWeight.W_600), alignment=ft.Alignment.CENTER_LEFT),
            ft.Divider(thickness=0),
            row1,
            ft.Divider(thickness=0),
            row2,
            table1
        ],
        scroll=ft.ScrollMode.AUTO
    )

    panel=ft.Container(content = main_column, bgcolor = "#171B24", padding = 20, expand = True)
    return panel


#payments panel


def popup_due_client_details(client_id):
    field_width = 600
    row_object = backend.payment_outstanding_projectwise_perclient(client_id)
    detailsfxn = popup_project_details 
    columns = ["Project", "Outstanding Amount", "Details"]
    client_name = backend.client_name(client_id)
    fields = [
        ft.Text(client_name, size = 26, weight=ft.FontWeight.BOLD ),
        ft.DataTable(
            columns=[ft.DataColumn(label=ft.Text(label ,weight=ft.FontWeight.BOLD)) 
                     for label  in columns],
            rows=[
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(row[1]))),
                        ft.DataCell(ft.Text(str(row[2]))),                         
                        ft.DataCell(ft.Button(content = ft.Text("Details"), on_click =lambda e, id=row[0]: detailsfxn(id))) #details take the project id, give it to repective functione whichever is needed to given thd accoring to tabel use for ex if project tab;e, it gets the project_id and gives the value to project_details() function defined which uses that id to retrieve the info for that project
                        # e is the click event; id stores this row's ID immediately jab rows ko id bant rahi hoti haii and passes it to details() later on click.
                    ])
                for row in row_object
                ]
        )
    ]
    container = ft.Container(
        content = ft.Column(
            controls=fields,
            spacing=12,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            wrap=False,
            scroll=ft.ScrollMode.AUTO   
        ),
        width=field_width,
        padding=10,  
    )    
    dialog = ft.AlertDialog(title = "Details", 
                            modal = False, #interaction with bg is enabled, click blank space to close popup
                            content=container,
                            bgcolor= "#202938",
                            actions=[
                                ft.TextButton("Close", on_click = lambda e: page.pop_dialog()),
                               ],
                            actions_alignment=ft.MainAxisAlignment.CENTER
                            )
    page.show_dialog(dialog)
    
def popup_new_payment():
    field_width = 900

    fields = [
            ft.Divider(thickness=0),    #0
            ft.TextField(label = "Amount",width = field_width, keyboard_type=ft.KeyboardType.NUMBER), #1
            ft.TextField(label ='Description',  width = field_width),   #2
            ft.Dropdown(label ='Project', width = field_width,  #3
                                options = [
                                    ft.DropdownOption(key = str(project[0]), text = project[1])
                                    for project in backend.dropdown_project_for_new_payment()
                                ]),
            ft.Column([
                            ft.Text("Payment Date", weight=ft.FontWeight.W_600),  
                            ft.CupertinoDatePicker(  width = 300, height = 70,    #[4].controls[1]
                                                    date_picker_mode=ft.CupertinoDatePickerMode.DATE )
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER),
    
        ]


    def save_values():
            #outputs->project_id, payment_date, amount, payment_desc
            values = [fields[3].value, fields[4].controls[1].value,fields[1].value, fields[2].value ]
            save_sucess=backend.new_payment(*values)
            if save_sucess[0] ==True:
                page.pop_dialog()
                page.show_dialog(ft.AlertDialog(content = ft.Container(ft.Text(save_sucess[1], weight=ft.FontWeight.BOLD,size=20)
                                                                       ,alignment=ft.Alignment.CENTER,height=30),
                                                bgcolor="#15803D"))
                global payments_panel_view
                payments_panel_view = payments_panel()
                main_row.controls[1].content = payments_panel_view #to refresh the panel by rebuilding it after new values
                page.update()                 
            elif save_sucess[0] ==False:
                page.pop_dialog()
                page.show_dialog(ft.AlertDialog(content = ft.Container(ft.Text(save_sucess[1], weight=ft.FontWeight.BOLD,size=20)
                                                                        ,alignment=ft.Alignment.CENTER,height=30),
                                                bgcolor="#B91C1C"))
                        
    container = ft.Container(
        content = ft.Column(
            controls=fields,
            spacing=12,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            wrap=False,
            scroll=ft.ScrollMode.AUTO   
        ),
        width=field_width,
        padding=10,  
    )    
    dialog = ft.AlertDialog(title = "New Payment", 
                            modal = False, #interaction with bg is enabled, click blank space to close popup
                            content=container,
                            bgcolor= "#202938",
                            actions=[
                                ft.TextButton("Close", on_click = lambda e: page.pop_dialog()),
                                ft.TextButton("Save", 
                                              on_click= save_values)

                            ],
                            actions_alignment=ft.MainAxisAlignment.CENTER
                            )
    page.show_dialog(dialog)

def popup_payment_details(payment_id):
    field_width = 900
    details = backend.fetch_payment_details(payment_id)
    #returns > project_id, payment_date, amount, payment_desc
    fields = [
            ft.Divider(thickness=0),    #0
            ft.TextField(label = "Amount", value= int(details[2]), width = field_width, keyboard_type=ft.KeyboardType.NUMBER), #1
            ft.TextField(label ='Description', value= details[3], width = field_width),   #2
            ft.Dropdown(label ='Project', value= details[0], width = field_width,  #3
                                options = [
                                    ft.DropdownOption(key = str(project[0]), text = project[1])
                                    for project in backend.dropdown_project_for_update_payment()
                                ]),
            ft.Column([
                            ft.Text("Payment Date", weight=ft.FontWeight.W_600),  
                            ft.CupertinoDatePicker(  width = 300, height = 70, value= details[1],    #[4].controls[1]
                                                    date_picker_mode=ft.CupertinoDatePickerMode.DATE )
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER),
    
        ]

    container = ft.Container(
        content = ft.Column(
            controls=fields,
            spacing=12,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            wrap=False,
            scroll=ft.ScrollMode.AUTO   
        ),
        width=field_width,
        padding=10,  
    )

    def save_values():
        #outputs->payment_id, project_id, payment_date, amount, payment_desc
        values = [payment_id, fields[3].value, fields[4].controls[1].value,
                  fields[1].value, fields[2].value ]
        save_sucess=backend.update_payment(*values)
        if save_sucess[0] ==True:
            page.pop_dialog()
            page.show_dialog(ft.AlertDialog(content = ft.Container(ft.Text(save_sucess[1], weight=ft.FontWeight.BOLD,size=20)
                                                                    ,alignment=ft.Alignment.CENTER,height=30),
                                            bgcolor="#15803D"))
            global payments_panel_view
            payments_panel_view = payments_panel()
            main_row.controls[1].content = payments_panel_view #to refresh the panel by rebuilding it after new values
            page.update()  

        elif save_sucess[0] ==False:
            page.pop_dialog()
            page.show_dialog(ft.AlertDialog(content = ft.Container(ft.Text(save_sucess[1], weight=ft.FontWeight.BOLD,size=20)
                                                                    ,alignment=ft.Alignment.CENTER,height=30),
                                            bgcolor="#B91C1C"))
                    
    def check_n_delete():
        delete_sucess=backend.delete_payment(payment_id)
        if delete_sucess == True:
            page.pop_dialog()
            page.show_dialog(ft.AlertDialog(
                        content = ft.Container(
                            ft.Text("Deleted", weight=ft.FontWeight.BOLD,size=20),
                            alignment=ft.Alignment.CENTER,height=30),
                        bgcolor="#15803D"))
            global payments_panel_view
            payments_panel_view = payments_panel()
            main_row.controls[1].content = payments_panel_view #to refresh the panel by rebuilding it after new values
            page.update()

        else:
            page.pop_dialog()   
            page.show_dialog(ft.AlertDialog(
                        content = ft.Container(
                            ft.Text("Delete Request Failed...",weight=ft.FontWeight.BOLD,size=20),
                            alignment=ft.Alignment.CENTER,height=30),
                        bgcolor="#B91C1C"))

    def delete_dialog():
        dialog = ft.AlertDialog(
            content=ft.Text("Are You Sure You want to DELETE this Payment entry??",
                            color="#9E6767"),
            bgcolor="#B91C1C",
            actions = [
                ft.TextButton("Cancel", on_click=lambda e:page.pop_dialog()),
                ft.TextButton("Delete!",on_click=lambda e:(page.pop_dialog(), check_n_delete()))
            ]
        )
        page.show_dialog(dialog)      
        
    dialog = ft.AlertDialog(title = "Payment Details", 
                            modal = False, #interaction with bg is enabled, click blank space to close popup
                            content=container,
                            bgcolor= "#202938",
                            actions=[
                                ft.TextButton("Close", on_click = lambda e: page.pop_dialog()),
                                ft.TextButton("Save Edits!", 
                                              on_click= save_values),
                                ft.TextButton("Delete", on_click= delete_dialog)

                            ],
                            actions_alignment=ft.MainAxisAlignment.CENTER
                            )
    page.show_dialog(dialog)

def payments_panel():
    row_cards = ft.Row(controls=[
                cards_payment("This Month",backend.payment_this_month,"#15803D"),
                cards_payment("Total Earnings", backend.payment_total,"#15803D"),
                cards_payment("Outstanding", backend.payment_outstanding,"#B91C1C")
                ],
                alignment=ft.MainAxisAlignment.SPACE_EVENLY
    )
    row1=ft.Container(ft.Row(controls=[
                ft.Container(ft.Text("Due Payment Clients", size = 23, color = "#FFFFFF",weight=ft.FontWeight.W_500), alignment=ft.Alignment.CENTER_LEFT),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                padding=20)
    payment_due_columns = ["Client Name", "Outstanding Amount"]
    table1 = ft.Container(table(payment_due_columns,backend.payment_outstanding_clientwise, popup_due_client_details),
                          expand=True,
                          alignment=ft.Alignment.CENTER)

    row2=ft.Container(ft.Row(controls=[
                ft.Container(ft.Text("All Payment", size = 23, color = "#FFFFFF",weight=ft.FontWeight.W_500), alignment=ft.Alignment.CENTER_LEFT),
                ft.OutlinedButton(content=ft.Text("+ New Entry"), on_click=popup_new_payment)
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                padding=20)
    payment_columns = ["Project", "Payment Date", "Amount"]
    table2 = ft.Container(table(payment_columns,backend.all_payments, popup_payment_details),
                          expand=True,
                          alignment=ft.Alignment.CENTER)    
    
    
    main_column = ft.Column(
        controls=[
            ft.Container(ft.Text("PAYMENTS", size = 40, color = "#FFFFFF", weight=ft.FontWeight.W_600), alignment=ft.Alignment.CENTER_LEFT),
            ft.Divider(thickness=0),
            row_cards,
            ft.Divider(thickness=0),
            row1,
            table1,
            ft.Divider(thickness=0),
            row2,
            table2
        ],
        scroll=ft.ScrollMode.AUTO
    )

    panel=ft.Container(content = main_column, bgcolor = "#171B24", padding = 20, expand = True)
    return panel


#skills panel


def popup_skill_details(skill_id):
    field_width = 900
    details = backend.fetch_skill_details(skill_id)
    #fetched details -> skill_name, skill_desc
    fields = [
            ft.Divider(thickness=0),
            ft.TextField(label ='Skill Name', value = details[0], width = field_width,),  
            ft.TextField(label ='Description', value = details[1], width = field_width), 
            ]
       
    container = ft.Container(
        content = ft.Column(
            controls=fields,
            spacing=12,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            wrap=False,
            scroll=ft.ScrollMode.AUTO   
        ),
        width=field_width,
        padding=10,  
    )    

    def save_values():
               #output fields ->  skill_name, skill_desc
            values = [skill_id, fields[1].value, fields[2].value ]
            save_sucess=backend.update_skill(*values)
            if save_sucess ==True:
                page.pop_dialog()
                page.show_dialog(ft.AlertDialog(content = ft.Container(ft.Text("Saved!", weight=ft.FontWeight.BOLD,size=20)
                                                                       ,alignment=ft.Alignment.CENTER,height=30),
                                                 bgcolor="#15803D"))
                global skills_panel_view
                skills_panel_view = skills_panel()
                main_row.controls[1].content = skills_panel_view
                page.update()

    def check_n_delete():
        delete_sucess=backend.delete_skill(skill_id)
        if delete_sucess == True:
            page.pop_dialog()
            page.show_dialog(ft.AlertDialog(
                        content = ft.Container(
                            ft.Text("Deleted", weight=ft.FontWeight.BOLD,size=20),
                            alignment=ft.Alignment.CENTER,height=30),
                        bgcolor="#15803D"))
            global skills_panel_view
            skills_panel_view = skills_panel()
            main_row.controls[1].content = skills_panel_view
            page.update()
        else:
            page.pop_dialog()   
            page.show_dialog(ft.AlertDialog(
                        content = ft.Container(
                            ft.Text("Failed! Skill is assigned to a project...",weight=ft.FontWeight.BOLD,size=20),
                            alignment=ft.Alignment.CENTER,height=30),
                        bgcolor="#B91C1C"))

    def delete_dialog():
        dialog = ft.AlertDialog(
            content=ft.Text("Are You Sure You want to DELETE this Skill??",
                            color="#9E6767"),
            bgcolor="#B91C1C",
            actions = [
                ft.TextButton("Cancel", on_click=lambda e:page.pop_dialog()),
                ft.TextButton("Delete!",on_click=lambda e:(page.pop_dialog(), check_n_delete()))
            ]
        )
        page.show_dialog(dialog)    
    
    dialog = ft.AlertDialog(title = "Skill Details", 
                            modal = False, #interaction with bg is enabled, click blank space to close popup
                            content=container,
                            bgcolor= "#202938",
                            actions=[
                                ft.TextButton("Close", on_click = lambda e: page.pop_dialog()),
                                ft.TextButton("Save", 
                                              on_click= save_values),
                                ft.TextButton("Delete", on_click= delete_dialog)

                            ],
                            actions_alignment=ft.MainAxisAlignment.CENTER
                            )
    page.show_dialog(dialog)

def popup_new_skill():
    field_width = 900
    fields = [
            ft.Divider(thickness=0),
            ft.TextField(label ='Skill Name',  width = field_width,),  
            ft.TextField(label ='Description',  width = field_width), 
            ]


    def save_values():
               #output fields ->  skill_name, skill_desc
            values = [fields[1].value, fields[2].value ]
            save_sucess=backend.new_skill(*values)
            if save_sucess ==True:
                page.pop_dialog()
                page.show_dialog(ft.AlertDialog(content = ft.Container(ft.Text("Saved!", weight=ft.FontWeight.BOLD,size=20)
                                                                       ,alignment=ft.Alignment.CENTER,height=30),
                                                 bgcolor="#15803D"))
                global skills_panel_view
                skills_panel_view = skills_panel()
                main_row.controls[1].content = skills_panel_view
                page.update()

    container = ft.Container(
        content = ft.Column(
            controls=fields,
            spacing=12,
            tight=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            wrap=False,
            scroll=ft.ScrollMode.AUTO   
        ),
        width=field_width,
        padding=10,  
    )    
    dialog = ft.AlertDialog(title = "New Skill", 
                            modal = False, #interaction with bg is enabled, click blank space to close popup
                            content=container,
                            bgcolor= "#202938",
                            actions=[
                                ft.TextButton("Close", on_click = lambda e: page.pop_dialog()),
                                ft.TextButton("Save", 
                                              on_click= save_values)

                            ],
                            actions_alignment=ft.MainAxisAlignment.CENTER
                            )
    page.show_dialog(dialog)

def skills_panel():    
    row1=ft.Container(ft.Row(controls=[
                ft.Container(ft.Text("MY SKILLS", size = 23, color = "#FFFFFF",weight=ft.FontWeight.W_500), alignment=ft.Alignment.CENTER_LEFT),
                ft.OutlinedButton(content=ft.Text("+ Add Skill"), on_click=popup_new_skill)
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                padding=ft.Padding.only(left=50, right=10, top= 10 , bottom= 10 )
                )
    skills_columns = ['Skill', 'Description']
    table1 = ft.Container(table(skills_columns, backend.fetch_skills_ndesc, popup_skill_details),
                          expand=True,
                          alignment=ft.Alignment.CENTER)
    
    main_column = ft.Column(
        controls=[
            ft.Container(ft.Text("SKILLS", size = 40, color = "#FFFFFF", weight=ft.FontWeight.W_600), alignment=ft.Alignment.CENTER_LEFT),
            
            ft.Divider(thickness=0),
            row1,
            table1
        ],
        scroll=ft.ScrollMode.AUTO
    )

    panel=ft.Container(content = main_column, bgcolor = "#171B24", padding = 20, expand = True)
    return panel
    

#final sidebar setup

projects_panel_view = projects_panel()
clients_panel_view = clients_panel()
payments_panel_view = payments_panel()
skills_panel_view = skills_panel()

def main_window():
    current_panel = ft.Column(controls=[projects_panel_view],
                              scroll=ft.ScrollMode.AUTO,
                              expand=True)
    def switch_panel(k):
        nonlocal current_panel
        if k == "projects":
            current_panel= projects_panel_view
        elif k == "clients":
            current_panel= clients_panel_view
        elif k == "payments":
            current_panel= payments_panel_view
        elif k == "skills":
            current_panel= skills_panel_view
        main_row.controls[1].content = current_panel
        page.update()

    sidebar = ft.Stack(
        controls = [
            ft.Column(
                    controls=[
                    ft.TextButton(content=ft.Row([ft.Icon(ft.Icons.FOLDER_COPY_ROUNDED),
                                                ft.Text("Projects",size = 18,weight=ft.FontWeight.W_600)]),
                                on_click=lambda e: switch_panel("projects")),
                    ft.TextButton(content=ft.Row([ft.Icon(ft.Icons.PEOPLE_ROUNDED),
                                                ft.Text("Clients",size = 18,weight=ft.FontWeight.W_600)]),
                                on_click=lambda e: switch_panel("clients")),
                    ft.TextButton(content=ft.Row([ft.Icon(ft.Icons.PAID_ROUNDED),
                                                ft.Text("Payments",size = 18,weight=ft.FontWeight.W_600)]),
                                on_click=lambda e: switch_panel("payments")),
                    ft.TextButton(content=ft.Row([ft.Icon(ft.Icons.ROCKET_LAUNCH_ROUNDED),
                                            ft.Text("Skills",size = 18,weight=ft.FontWeight.W_600)]),
                            on_click=lambda e: switch_panel("skills"))
                    ],
                    scroll=ft.ScrollMode.AUTO,
                    alignment=ft.MainAxisAlignment.CENTER,
                    expand=True
            ),
            ft.Container(
                content=ft.Image(src="LOGO.png", width=180, height=40, fit=ft.BoxFit.CONTAIN),
                width=190,
                height=65,
                alignment=ft.Alignment(0, -1), 
                #this alignment is the coordinates on cartesian plane for 9 types of positioning
            )
        ],
        expand=True
    )
    
    global main_row

    main_row = ft.Row(controls=[
                ft.Container(content=sidebar, max_width= 200, width=200, bgcolor="#293B52", padding=15), 
                ft.Container(content=current_panel, expand= True)
                ])
    win = ft.Container(content=main_row, bgcolor= "#171B24", expand=True)
    return win


ft.run(main)


