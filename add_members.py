from app import app, db, Member

new_members = [
    { "name": "Vishwanath", "roll_no": "-", "branch": "-", "year_sem": "-", "phone": "-", "email": "kvishwanathcsd_256739@mgit.ac.in", "role": "Member" },
    { "name": "I. Laasya Reddy", "roll_no": "-", "branch": "-", "year_sem": "-", "phone": "-", "email": "ilaasyareddy_csd256727@mgit.ac.in", "role": "Member" },
    { "name": "Saijeshwanth", "roll_no": "-", "branch": "-", "year_sem": "-", "phone": "-", "email": "bsaijeshwanth_csd256715@gmail.com", "role": "Member" },
    { "name": "Md Faisal Tabrez", "roll_no": "-", "branch": "-", "year_sem": "-", "phone": "-", "email": "Mfaisaltabrez_cse230535@mgit.ac.in", "role": "Member" },
    { "name": "T. Shashank", "roll_no": "-", "branch": "-", "year_sem": "-", "phone": "-", "email": "tshashank_csb243261@mgit.ac.in", "role": "Member" },
    { "name": "P.Sri Manya", "roll_no": "-", "branch": "-", "year_sem": "-", "phone": "-", "email": "psrimanya_cse2405a9@mgit.ac.in", "role": "Member" },
    { "name": "Rishanth Patkar", "roll_no": "-", "branch": "-", "year_sem": "-", "phone": "-", "email": "prishanth_cse2505q2@mgit.ac.in", "role": "Member" },
    { "name": "Hemesh Reddy", "roll_no": "-", "branch": "-", "year_sem": "-", "phone": "-", "email": "nhemeshreddy_csd256745@mgit.ac.in", "role": "Member" },
    { "name": "Prisha Vishal Mistry", "roll_no": "-", "branch": "-", "year_sem": "-", "phone": "-", "email": "pvishalmistry_csd256750@mgit.ac.in", "role": "Member" },
    { "name": "A.P.S.Karthik", "roll_no": "-", "branch": "-", "year_sem": "-", "phone": "-", "email": "apramodsaikarthik_civ240102@mgit.ac.in", "role": "Member" },
    { "name": "Likhitha Yepalagunta", "roll_no": "-", "branch": "-", "year_sem": "-", "phone": "-", "email": "ylikhitha_cse240564@mgit.ac.in", "role": "Member" },
    { "name": "Hasini Suppala", "roll_no": "-", "branch": "-", "year_sem": "-", "phone": "-", "email": "shasini_csd256760@mgit.ac.in", "role": "Member" },
    { "name": "Purna Chandra Pranav Baggam", "roll_no": "-", "branch": "-", "year_sem": "-", "phone": "-", "email": "pranavbaggam8@gmail.com", "role": "Member" },
    { "name": "T S Karthik", "roll_no": "-", "branch": "-", "year_sem": "-", "phone": "-", "email": "tsiddharthakarthik_cse240554@mgit.ac.in", "role": "Member" },
    { "name": "Thulluri Karthikeya Narayana", "roll_no": "-", "branch": "-", "year_sem": "-", "phone": "-", "email": "tkarthikeyanarayana_csm246662@mgit.ac.in", "role": "Member" },
    { "name": "Shreyash Nuguru", "roll_no": "-", "branch": "-", "year_sem": "-", "phone": "-", "email": "nshreyash_csb253237@mgit.ac.in", "role": "Member" },
    { "name": "Sharan Mittapalli", "roll_no": "-", "branch": "-", "year_sem": "-", "phone": "-", "email": "smittapalli_csd256756@mgit.ac.in", "role": "Member" },
    { "name": "Akshayapriya", "roll_no": "-", "branch": "-", "year_sem": "-", "phone": "-", "email": "aakshayapriya_cse230570@mgit.ac.in", "role": "Member" },
    { "name": "Saketh Reddy Ginne", "roll_no": "-", "branch": "-", "year_sem": "-", "phone": "-", "email": "gsakethreddy_cse2505l9@mgit.ac.in", "role": "Member" },
    { "name": "Vaishnavi Guttapally", "roll_no": "-", "branch": "CSE", "year_sem": "2nd", "phone": "-", "email": "gvaishnavi_cse240589@mgit.ac.in", "role": "Member" }
]

with app.app_context():
    count = 0
    for data in new_members:
        if not Member.query.filter_by(email=data['email']).first():
            member = Member(
                name=data['name'],
                roll_no=data['roll_no'],
                branch=data['branch'],
                year_sem=data['year_sem'],
                phone=data['phone'],
                email=data['email'],
                role=data['role'],
                display_order=999
            )
            db.session.add(member)
            count += 1
    db.session.commit()
    print(f"Added {count} new members.")
