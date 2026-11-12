"""Estimand catalog and labeled questions for the IDBench estimand-classification task.

ESTIMANDS mirrors the "Estimands" tab of the smoking_cancer_estimands sheet (40 rows).
QUESTIONS holds causal questions written in plain language. Each one targets exactly one
estimand, which is its ground-truth label. Every estimand has the sheet's smoking example
(domain "health (sheet)") plus four new questions from other domains.
"""

# (row, key, group, name, potential-outcomes definition)
ESTIMANDS = [
    (1, "ATE", "Basic treatment effects", "Average Treatment Effect (ATE)", "E[Y(1) − Y(0)]"),
    (2, "ATT", "Basic treatment effects", "Average Treatment Effect on the Treated (ATT)", "E[Y(1) − Y(0) | T=1]"),
    (3, "ATU", "Basic treatment effects", "Average Treatment Effect on the Untreated (ATU)", "E[Y(1) − Y(0) | T=0]"),
    (4, "ATO", "Basic treatment effects", "Average Treatment Effect in the Overlap Population (ATO)", "E[e(X)(1 − e(X))τ(X)] / E[e(X)(1 − e(X))]"),
    (5, "CATE", "Basic treatment effects", "Conditional Average Treatment Effect (CATE)", "E[Y(1) − Y(0) | X=x]"),
    (6, "ITT", "Basic treatment effects", "Intention-to-Treat Effect (ITT)", "E[Y(Z=1) − Y(Z=0)]"),
    (7, "LATE", "Basic treatment effects", "Local Average Treatment Effect (LATE)", "E[Y(1) − Y(0) | complier]"),
    (8, "ATE_CUTOFF", "Basic treatment effects", "Average Treatment Effect at the Cutoff", "E[Y(1) − Y(0) | S=c]"),
    (9, "LATE_CUTOFF", "Basic treatment effects", "Local Average Treatment Effect at the Cutoff (LATE at the cutoff)", "E[Y(1) − Y(0) | S=c, complier]"),
    (10, "MTE", "Basic treatment effects", "Marginal Treatment Effect (MTE)", "E[Y(1) − Y(0) | U=u]"),
    (11, "QTE", "Distributional effects", "Quantile Treatment Effect (QTE)", "Q_q[Y(1)] − Q_q[Y(0)]"),
    (12, "QTT", "Distributional effects", "Quantile Treatment Effect on the Treated (QTT)", "Q_q[Y(1) | T=1] − Q_q[Y(0) | T=1]"),
    (13, "LQTE", "Distributional effects", "Local Quantile Treatment Effect (LQTE)", "Q_q[Y(1) | complier] − Q_q[Y(0) | complier]"),
    (14, "SURVIVAL", "Distributional effects", "Survival Effect", "P(D(1) ≤ t) − P(D(0) ≤ t)"),
    (15, "DOSE_RESPONSE", "Doses and policies", "Dose-Response Curve", "E[Y(t)] for each t"),
    (16, "INCREMENTAL_DOSE", "Doses and policies", "Incremental Dose Effect (Slope of the Dose-Response Curve)", "d/dt E[Y(t)]"),
    (17, "POLICY_VALUE", "Doses and policies", "Policy Value", "E[Y(π(X))]"),
    (18, "MTP", "Doses and policies", "Modified Treatment Policy Effect (MTP effect)", "E[Y(q(T))] − E[Y]"),
    (19, "CDE", "Mechanisms", "Controlled Direct Effect (CDE)", "E[Y(1,m) − Y(0,m)]"),
    (20, "NDE", "Mechanisms", "Natural Direct Effect (NDE)", "E[Y(1,M(0)) − Y(0,M(0))]"),
    (21, "NIE", "Mechanisms", "Natural Indirect Effect (NIE)", "E[Y(1,M(1)) − Y(1,M(0))]"),
    (22, "IDE", "Mechanisms", "Interventional Direct Effect (IDE)", "E[Y(1,G_0) − Y(0,G_0)]"),
    (23, "IIE", "Mechanisms", "Interventional Indirect Effect (IIE)", "E[Y(1,G_1) − Y(1,G_0)]"),
    (24, "SUSTAINED_REGIME", "Time-varying settings", "Sustained Treatment Regime Effect", "E[Y(1,1,1) − Y(0,0,0)]"),
    (25, "DTR", "Time-varying settings", "Dynamic Treatment Regime Effect (DTR effect)", "E[Y(d) − Y(d′)]"),
    (26, "ATT_GT", "Time-varying settings", "Group-Time Average Treatment Effect on the Treated (ATT(g,t))", "E[Y_t(g) − Y_t(∞) | G=g]"),
    (27, "SINGLE_UNIT", "Time-varying settings", "Single Treated Unit Effect", "Y_1t(1) − Y_1t(0)"),
    (28, "DIRECT_INTERFERENCE", "Interference", "Direct Effect under Interference", "E[Y(1,α) − Y(0,α)]"),
    (29, "SPILLOVER", "Interference", "Spillover Effect (Indirect Effect under Interference)", "E[Y(0,α) − Y(0,α′)]"),
    (30, "TOTAL_INTERFERENCE", "Interference", "Total Effect under Interference", "E[Y(1,1) − Y(0,0)]"),
    (31, "PER_PROTOCOL", "Post-treatment events and noncompliance", "Per-Protocol Effect", "E[Y(z=1, full adherence) − Y(z=0, full adherence)]"),
    (32, "PSE", "Post-treatment events and noncompliance", "Principal Stratum Effect (PSE)", "E[Y(1) − Y(0) | L(1)=1, L(0)=1]"),
    (33, "ITE", "Unit-level counterfactuals", "Individual Treatment Effect (ITE)", "Y_i(1) − Y_i(0)"),
    (34, "PN", "Unit-level counterfactuals", "Probability of Necessity (PN)", "P(Y(0)=0 | T=1, Y=1)"),
    (35, "PS", "Unit-level counterfactuals", "Probability of Sufficiency (PS)", "P(Y(1)=1 | T=0, Y=0)"),
    (36, "PNS", "Unit-level counterfactuals", "Probability of Necessity and Sufficiency (PNS)", "P(Y(1)=1, Y(0)=0)"),
    (37, "INTERACTION", "Joint exposures", "Causal Interaction", "E[Y(1,1)] − E[Y(1,0)] − E[Y(0,1)] + E[Y(0,0)]"),
    (38, "OPTIMAL_RULE", "Doses and policies", "Optimal Treatment Rule", "π* = argmax_π E[Y(π(X))]"),
    (39, "PATH_SPECIFIC", "Mechanisms", "Path-Specific Effect", "E[Y(0, M₁(1), M₂(0))] − E[Y(0)]"),
    (40, "SEPARABLE", "Mechanisms", "Separable Effect", "E[Y(n=1, c=1)] − E[Y(n=1, c=0)]"),
]

# (label key, domain, question)
QUESTIONS = [
    # 1 ATE
    ("ATE", "health (sheet)", "How would cancer risk differ if everyone smoked vs. no one?"),
    ("ATE", "education", "A district is considering giving every student a laptop. Across all students in the district, how much would average test scores change if every student got a laptop compared with if no student did?"),
    ("ATE", "labor", "How much would average annual earnings across the whole adult population change if everyone completed a job-training course versus if nobody did?"),
    ("ATE", "medicine", "If every patient in the hospital system received the new blood-pressure drug rather than none of them, how different would the average stroke rate be?"),
    ("ATE", "tech", "Across all users of a streaming app, how much would average weekly watch time change if everyone saw the redesigned home page instead of no one?"),

    # 2 ATT
    ("ATT", "health (sheet)", "How much did smoking raise cancer risk among smokers?"),
    ("ATT", "education", "Some students chose to attend a summer bridge program. For the students who attended, how much higher are their first-year GPAs than they would have been had they not attended?"),
    ("ATT", "labor", "Among workers who joined a union, how much did membership raise their wages relative to what those same workers would have earned without joining?"),
    ("ATT", "medicine", "For the patients who actually had knee replacement surgery, how much did the surgery reduce their pain compared with what they would have experienced without it?"),
    ("ATT", "tech", "Among customers who signed up for the premium loyalty tier, how much more did they spend this year than they would have spent had they stayed on the free tier?"),

    # 3 ATU
    ("ATU", "health (sheet)", "How much would smoking raise risk among non-smokers?"),
    ("ATU", "education", "Many students skipped the optional tutoring. If the students who skipped it had taken tutoring instead, how much would their exam scores have changed?"),
    ("ATU", "labor", "For unemployed people who did not enroll in the job-search assistance program, how would enrolling have changed their chance of finding a job?"),
    ("ATU", "medicine", "Among people who did not get vaccinated, how much would vaccination have reduced their infection risk?"),
    ("ATU", "business", "For firms that did not adopt the new inventory software, how would their productivity have changed if they had adopted it?"),

    # 4 ATO
    ("ATO", "health (sheet)", "What is the effect among people who could plausibly smoke or not?"),
    ("ATO", "education", "Counselors sometimes place students in honors classes and sometimes don't. Focusing on students whose profiles make honors placement a toss-up, and weighting each student more the closer their placement odds were to 50-50, what is the effect of honors placement on test scores?"),
    ("ATO", "labor", "Among job seekers whose characteristics make them about equally likely to receive a wage subsidy or not, with the most weight on those whose receipt was closest to a coin flip, what is the subsidy's effect on employment?"),
    ("ATO", "medicine", "Doctors disagree about statins for patients with borderline cholesterol. For patients whose characteristics put them in clinical equipoise, with patients weighted by how uncertain their prescription was, what is the effect of statins on heart attacks?"),
    ("ATO", "tech", "Setting aside users whom the targeting system would almost always or almost never show a discount, and emphasizing users whose chance of seeing it was near 50%, what is the discount's effect on purchases?"),

    # 5 CATE
    ("CATE", "health (sheet)", "What is the effect among people with a family history of lung cancer?"),
    ("CATE", "education", "What is the effect of smaller class sizes on reading scores for students from low-income families?"),
    ("CATE", "labor", "How much does a job-training program raise earnings specifically for workers over age 50?"),
    ("CATE", "medicine", "For patients with type 2 diabetes, what is the average effect of the new drug on kidney function?"),
    ("CATE", "tech", "What is the effect of push notifications on daily engagement among users who joined in the last month?"),

    # 6 ITT
    ("ITT", "health (sheet)", "What is the effect of offering a quit program? Z=1 means offered."),
    ("ITT", "education", "A lottery offered some families vouchers for private school, and not all winners used them. What is the effect of being offered a voucher on children's test scores?"),
    ("ITT", "labor", "Workers were randomly mailed invitations to a retirement savings seminar. What is the effect of receiving the invitation on savings, whether or not they attended?"),
    ("ITT", "medicine", "In a trial, patients were randomly assigned to physical therapy or usual care, but some didn't follow their assignment. What is the effect of being assigned to physical therapy on recovery, regardless of the care they actually received?"),
    ("ITT", "tech", "A random half of users were offered a free trial of a meditation app. What is the effect of the offer on reported stress?"),

    # 7 LATE
    ("LATE", "health (sheet)", "What is the effect of smoking among people who quit only if offered the program?"),
    ("LATE", "education", "A lottery offered private-school vouchers. Some winners didn't use them, and some losers enrolled anyway. What is the effect of attending private school among children who attend if and only if their family wins the lottery?"),
    ("LATE", "labor", "Draft lottery numbers affected who served in the military. What is the effect of military service on later earnings for men who served because of a low draft number but would not have served otherwise?"),
    ("LATE", "medicine", "Patients were randomly sent reminders to get a flu shot. What is the effect of the flu shot on hospitalization among people who get vaccinated if and only if they receive a reminder?"),
    ("LATE", "tech", "Some users got a random prompt suggesting two-factor authentication. Among users who turn it on only when prompted, what is its effect on account takeovers?"),

    # 8 ATE at the cutoff
    ("ATE_CUTOFF", "health (sheet)", "A law bans sales to people born after a set date. What is the ban's effect on people born right at that date? B=1 means banned."),
    ("ATE_CUTOFF", "education", "Students scoring 80 or above on an entrance exam are always admitted to an elite high school, and no one below 80 is. What is the effect of admission on college enrollment for students who scored exactly 80?"),
    ("ATE_CUTOFF", "labor", "Firms with 50 or more employees must follow a labor regulation, and all of them do. What is the regulation's effect on wages at firms right at the 50-employee threshold?"),
    ("ATE_CUTOFF", "medicine", "Patients with a risk score of 7.5% or higher are always prescribed a drug, and those below never are. What is the drug's effect for patients right at 7.5%?"),
    ("ATE_CUTOFF", "policy", "By law, towns with more than 10,000 residents receive a federal grant, and smaller towns don't. What is the grant's effect on public spending for towns right at 10,000 residents?"),

    # 9 LATE at the cutoff
    ("LATE_CUTOFF", "health (sheet)", "A law bans cigarette sales to people born after a set date, but some people still find ways to smoke. What is the effect of smoking on people born right at that date whom the ban stops from smoking?"),
    ("LATE_CUTOFF", "education", "Scoring 80 or above makes students eligible for a scholarship, but not all eligible students accept it and a few below 80 get it on appeal. What is the scholarship's effect on graduation for students right at 80 who take it only because they crossed the threshold?"),
    ("LATE_CUTOFF", "medicine", "Turning 65 makes people eligible for a screening program, which raises uptake but doesn't make it universal. Among people right at age 65 who get screened only because they became eligible, what is the effect of screening on mortality?"),
    ("LATE_CUTOFF", "finance", "Applicants with credit scores of 700 or more are offered a lower interest rate, but some don't take it. For borrowers right at 700 who take the low rate only because they cleared the cutoff, what is its effect on default?"),
    ("LATE_CUTOFF", "labor", "Workers with at least 5 years of tenure qualify for extended unemployment benefits, but take-up is partial. For workers right at 5 years who claim the benefits only because they qualify, what is the effect on unemployment duration?"),

    # 10 MTE
    ("MTE", "health (sheet)", "What is the effect of smoking at a given level of resistance to smoking?"),
    ("MTE", "education", "People differ in an unobserved reluctance to attend college. What is the return to college for people at a specific level of that reluctance?"),
    ("MTE", "labor", "What is the effect of job training for workers whose unobserved distaste for training puts them exactly at the margin of enrolling when the enrollment probability is 30%?"),
    ("MTE", "medicine", "Patients differ in unobserved resistance to undergoing surgery. What is the effect of surgery for patients at the 40th percentile of that resistance?"),
    ("MTE", "agriculture", "Farmers differ in an unobserved cost of adopting a new seed variety. What is the yield gain from adoption for farmers at a given level of that cost?"),

    # 11 QTE
    ("QTE", "health (sheet)", "How does smoking change the 10th percentile of lung function?"),
    ("QTE", "education", "How would the 25th percentile of test scores change if every student got tutoring, compared with if no student did?"),
    ("QTE", "labor", "How would the 10th percentile of the earnings distribution change if all workers received a training voucher versus none?"),
    ("QTE", "medicine", "How would the median hospital stay change if all patients were treated under the new protocol rather than none?"),
    ("QTE", "tech", "What would happen to the 90th percentile of page-load times if every server used the new caching system instead of none?"),

    # 12 QTT
    ("QTT", "health (sheet)", "Among smokers, how does smoking change the 10th percentile of their lung function compared with what it would have been had they not smoked?"),
    ("QTT", "education", "Among students who enrolled in a charter school, how did enrolling change the 10th percentile of their test scores relative to what it would have been without enrolling?"),
    ("QTT", "labor", "For workers who took a training voucher, how did it change the median of their earnings compared with their earnings had they not taken it?"),
    ("QTT", "medicine", "Among patients who took the medication, how did it change the 75th percentile of their blood pressure compared with what it would have been without it?"),
    ("QTT", "tech", "For sellers who opted into promoted listings, how did promotion shift the 90th percentile of their sales?"),

    # 13 LQTE
    ("LQTE", "health (sheet)", "Smokers were randomly offered a quit program. Among people who quit only if offered the program, how does smoking change the 10th percentile of lung function?"),
    ("LQTE", "labor", "Job training was offered at random, and not everyone accepted. How does training change the median earnings of people who train only if offered?"),
    ("LQTE", "education", "Among students who attend a magnet school only because they won its admission lottery, how does attending change the 20th percentile of their test scores?"),
    ("LQTE", "medicine", "Some patients were randomly encouraged to exercise. Among those who exercise only when encouraged, how does exercising change the 90th percentile of blood sugar?"),
    ("LQTE", "energy", "Among households that install solar panels only because they were randomly offered a subsidy, how does installing change the lower quartile of their energy bills?"),

    # 14 Survival
    ("SURVIVAL", "health (sheet)", "How does smoking change the risk of a lung cancer diagnosis by age 70, counting deaths from other causes as no diagnosis?"),
    ("SURVIVAL", "medicine", "How does a new chemotherapy change the probability of being alive five years after diagnosis?"),
    ("SURVIVAL", "labor", "How does a job-training program change the probability that an unemployed person finds a job within six months?"),
    ("SURVIVAL", "education", "How does a mentoring program change the risk that a student drops out of college by the end of their third year?"),
    ("SURVIVAL", "tech", "How does a new onboarding flow change the share of subscribers who cancel within 90 days of signing up?"),

    # 15 Dose-response curve
    ("DOSE_RESPONSE", "health (sheet)", "What is cancer risk at each number of pack-years?"),
    ("DOSE_RESPONSE", "education", "What would the average test score be at each number of weekly tutoring hours, from 0 to 10?"),
    ("DOSE_RESPONSE", "medicine", "How does average heart disease risk vary across levels of daily sodium intake, if intake were set to each level?"),
    ("DOSE_RESPONSE", "agriculture", "What would average crop yield be at each amount of fertilizer applied per hectare?"),
    ("DOSE_RESPONSE", "tech", "What would average user retention be at each number of push notifications sent per week?"),

    # 16 Incremental dose effect
    ("INCREMENTAL_DOSE", "health (sheet)", "How much does a small increase in pack-years change risk?"),
    ("INCREMENTAL_DOSE", "education", "How much does one additional hour of weekly tutoring change test scores?"),
    ("INCREMENTAL_DOSE", "labor", "How much do earnings change for a small increase in years of schooling?"),
    ("INCREMENTAL_DOSE", "medicine", "How much does a 1 mg increase in the daily dose change blood pressure?"),
    ("INCREMENTAL_DOSE", "business", "How much does a one-dollar increase in price change weekly demand?"),

    # 17 Policy value
    ("POLICY_VALUE", "health (sheet)", "What would cancer risk be if a rule offered the quit program only to people with a family history of lung cancer?"),
    ("POLICY_VALUE", "education", "What would the average graduation rate be if tutoring were given only to students with a GPA below 2.5?"),
    ("POLICY_VALUE", "labor", "What would the overall employment rate be under a rule that offers job training only to people unemployed for more than a year?"),
    ("POLICY_VALUE", "medicine", "What would the overall stroke rate be if the anticoagulant were prescribed only to patients over 75?"),
    ("POLICY_VALUE", "tech", "What would average revenue per user be if discounts were sent only to users who haven't purchased in 60 days?"),

    # 18 Modified treatment policy
    ("MTP", "health (sheet)", "What if every smoker smoked 5 fewer cigarettes per day?"),
    ("MTP", "nutrition", "How would obesity rates change if everyone's daily calorie intake fell by 10% from its current level?"),
    ("MTP", "transport", "How would traffic deaths change if every driver drove 5 mph slower than they currently do?"),
    ("MTP", "education", "If every student studied one hour more per week than they currently do, how would average grades change?"),
    ("MTP", "environment", "How would pollution-related hospitalizations change if each factory cut its emissions by 20% from its actual level?"),

    # 19 Controlled direct effect
    ("CDE", "health (sheet)", "What is the effect if everyone's tar level were fixed at m?"),
    ("CDE", "education", "What is the effect of a parenting program on children's behavior if every family's reading time were fixed at 3 hours a week?"),
    ("CDE", "labor", "What is the effect of a college degree on earnings if everyone were placed in the same occupation?"),
    ("CDE", "medicine", "What is the effect of an exercise program on heart disease if everyone's cholesterol were held at 200 mg/dL?"),
    ("CDE", "tech", "What is the effect of a redesigned checkout on purchases if page-load time were fixed at 2 seconds for all users?"),

    # 20 Natural direct effect
    ("NDE", "health (sheet)", "What is the effect if tar stayed at each person's non-smoking level?"),
    ("NDE", "labor", "What is the effect of a job-training program on earnings if each person's job-search effort stayed at the level it would have had without training?"),
    ("NDE", "education", "What is the effect of a mentoring program on graduation if each student's attendance stayed at what it would have been without mentoring?"),
    ("NDE", "medicine", "What would the drug's effect on survival be if each patient's tumor size stayed at the level it would naturally reach without the drug?"),
    ("NDE", "business", "What is the effect of a price cut on revenue if each customer's ad exposure stayed at what it would have been without the price cut?"),

    # 21 Natural indirect effect
    ("NIE", "health (sheet)", "How much of the effect comes through tar?"),
    ("NIE", "labor", "How much of a job-training program's effect on earnings comes through its effect on each person's job-search effort?"),
    ("NIE", "education", "What part of a mentoring program's effect on graduation works by changing each student's attendance?"),
    ("NIE", "medicine", "How much of a statin's effect on heart attacks is due to its lowering of each patient's LDL cholesterol?"),
    ("NIE", "business", "How much of a marketing campaign's effect on sales is driven by the increase it causes in each customer's website visits?"),

    # 22 Interventional direct effect
    ("IDE", "health (sheet)", "What is the effect if tar were drawn from the non-smoking distribution?"),
    ("IDE", "labor", "What is the effect of job training on earnings if each person's job-search effort were a random draw from the effort distribution of untrained people with similar characteristics?"),
    ("IDE", "education", "What is the effect of mentoring on graduation if each student's attendance were randomly drawn from the attendance distribution of comparable unmentored students?"),
    ("IDE", "medicine", "What is the drug's effect on survival if each patient's tumor size were a random draw from the tumor-size distribution of similar untreated patients?"),
    ("IDE", "business", "What is the effect of a price cut on revenue if each customer's ad exposure were randomly drawn from the exposure distribution seen without the price cut?"),

    # 23 Interventional indirect effect
    ("IIE", "health (sheet)", "What changes if the tar distribution shifts from non-smoking to smoking?"),
    ("IIE", "labor", "With everyone trained, how much would earnings change if job-search effort were drawn from the trained people's effort distribution rather than the untrained people's?"),
    ("IIE", "education", "With mentoring in place, how would graduation change if students' attendance were drawn from the mentored attendance distribution instead of the unmentored one?"),
    ("IIE", "medicine", "With all patients on the drug, how would survival change if tumor sizes were drawn from the treated distribution rather than the untreated distribution, for patients with the same covariates?"),
    ("IIE", "business", "With the price cut in place, how would revenue change if customers' ad exposure were drawn from the post-cut exposure distribution rather than the pre-cut one?"),

    # 24 Sustained treatment regime
    ("SUSTAINED_REGIME", "health (sheet)", "What is the effect of smoking in all three decades vs. never?"),
    ("SUSTAINED_REGIME", "education", "What is the effect on reading at age 8 of attending a high-quality preschool for all three years versus none of them?"),
    ("SUSTAINED_REGIME", "medicine", "What would the difference in hip fractures be if women took calcium supplements every year for ten years versus never?"),
    ("SUSTAINED_REGIME", "business", "What is the effect on firm growth of receiving an export subsidy in each of five consecutive years versus in none of them?"),
    ("SUSTAINED_REGIME", "aging", "What is the effect on cognitive decline of exercising regularly in every decade from age 40 to 70 versus never?"),

    # 25 Dynamic treatment regime
    ("DTR", "health (sheet)", "What if smokers quit when symptoms appear vs. never quit?"),
    ("DTR", "medicine", "Comparing a rule that starts HIV treatment when CD4 count drops below 350 with one that starts below 200, what is the difference in survival?"),
    ("DTR", "education", "What is the difference in reading outcomes between adding tutoring whenever a student's monthly score falls below 60 and never adding tutoring?"),
    ("DTR", "labor", "How would long-term employment differ between a rule that intensifies job counseling once someone has been unemployed for three months and a rule of always giving light counseling?"),
    ("DTR", "medicine", "Comparing a rule that escalates insulin when HbA1c exceeds 7% at a quarterly check with one that escalates at 8%, what is the difference in complications?"),

    # 26 Group-time ATT
    ("ATT_GT", "health (sheet)", "What is the effect of a smoking ban in year t on states that adopted it in year a? Y is the state's cancer rate."),
    ("ATT_GT", "labor", "States raised their minimum wage in different years. For states that raised it in 2015, what was the effect on teen employment in 2018?"),
    ("ATT_GT", "medicine", "Hospitals adopted electronic records in different years. For hospitals that adopted in 2012, what was the effect on readmission rates in 2014?"),
    ("ATT_GT", "education", "Districts switched to a four-day school week in different years. What was the effect on 2020 test scores for districts that switched in 2017?"),
    ("ATT_GT", "transport", "Ride-sharing launched in cities at different dates. For cities where it launched in 2013, what was its effect on drunk-driving crashes in 2016?"),

    # 27 Single treated unit
    ("SINGLE_UNIT", "health (sheet)", "What is the effect of a tobacco law on one state's cancer rate in year t?"),
    ("SINGLE_UNIT", "economics", "One country joined a currency union in 2002. What was the effect of joining on that country's GDP in 2010?"),
    ("SINGLE_UNIT", "policy", "What was the effect of a new stadium on its host city's tourism revenue in the year after it opened?"),
    ("SINGLE_UNIT", "medicine", "One hospital switched to nurse-led triage last year. What was the effect on that hospital's emergency room wait times this year?"),
    ("SINGLE_UNIT", "policy", "One state legalized recreational cannabis in 2014. What was the effect on that state's traffic fatalities in 2017?"),

    # 28 Direct effect under interference
    ("DIRECT_INTERFERENCE", "health (sheet)", "What is the effect of my own smoking, with others' smoking held fixed?"),
    ("DIRECT_INTERFERENCE", "global health", "In villages where half of households receive deworming pills, what is the effect of a child's own deworming on their school attendance, with village coverage held at 50%?"),
    ("DIRECT_INTERFERENCE", "medicine", "Vaccination protects both the vaccinated and those around them. What is the effect of a person's own vaccination on their infection risk when the share of their community that is vaccinated is held at 30%?"),
    ("DIRECT_INTERFERENCE", "education", "In classrooms where half of the students get tutoring, and tutored students help their classmates, what is the effect of a student's own tutoring on their score?"),
    ("DIRECT_INTERFERENCE", "labor", "Training spreads between coworkers. In teams where a fixed share of colleagues are trained, what is the effect of a worker's own training on their productivity?"),

    # 29 Spillover effect
    ("SPILLOVER", "health (sheet)", "How does others' smoking affect a non-smoker through secondhand smoke?"),
    ("SPILLOVER", "medicine", "For unvaccinated people, how does infection risk change when 70% rather than 20% of their community is vaccinated?"),
    ("SPILLOVER", "education", "How do the test scores of untutored students change when more of their classmates receive tutoring?"),
    ("SPILLOVER", "labor", "How does a job-search program affect the employment chances of workers in the same labor market who did not take part?"),
    ("SPILLOVER", "tech", "For users who did not see an ad, how does their purchasing change when more of their friends saw it?"),

    # 30 Total effect under interference
    ("TOTAL_INTERFERENCE", "health (sheet)", "How would risk differ if the whole community smoked vs. no one?"),
    ("TOTAL_INTERFERENCE", "medicine", "Vaccines protect others as well as the vaccinated. How would a person's infection risk differ between a town where everyone is vaccinated and one where no one is?"),
    ("TOTAL_INTERFERENCE", "education", "Bullying behavior spreads between classmates. Comparing schools where every student gets an anti-bullying program with schools where none do, how does each student's chance of being bullied differ?"),
    ("TOTAL_INTERFERENCE", "agriculture", "Pests spread between neighboring farms. What is the difference in each farm's yield between a district where every farmer plants pest-resistant seeds and one where none do?"),
    ("TOTAL_INTERFERENCE", "tech", "A collaboration tool is more useful when coworkers also use it. How does each member's productivity differ between teams where everyone uses it and teams where no one does?"),

    # 31 Per-protocol effect
    ("PER_PROTOCOL", "health (sheet)", "In a trial, what is the effect if everyone followed their assigned quit or usual-care arm?"),
    ("PER_PROTOCOL", "medicine", "In a trial of a daily exercise program versus usual activity, many participants didn't stick to their assigned arm. What would the effect on blood pressure be if everyone had fully followed their assignment?"),
    ("PER_PROTOCOL", "education", "In a randomized tutoring trial with spotty attendance, what would the effect on scores be if every student had followed their assigned arm exactly?"),
    ("PER_PROTOCOL", "medicine", "A trial compared a 6-month antibiotic course with a 3-month course, but many patients stopped early. What would the difference in cure rates be if every patient had completed their assigned course?"),
    ("PER_PROTOCOL", "labor", "In a randomized job-coaching study, what would the effect on employment be if everyone had attended all of their assigned sessions and no one in the control arm had found coaching elsewhere?"),

    # 32 Principal stratum effect
    ("PSE", "health (sheet)", "Some people die before age 70. What is the effect among those who'd survive to 70 either way?"),
    ("PSE", "labor", "Job training affects whether people find work, and wages are seen only for the employed. What is the effect of training on wages among people who would be employed whether or not they trained?"),
    ("PSE", "education", "Some students drop out before the final exam. What is the effect of tutoring on final exam scores among students who would sit the exam whether or not they were tutored?"),
    ("PSE", "medicine", "In a cancer trial, quality of life is measured only for survivors. What is the effect on quality of life among patients who would survive one year under either treatment?"),
    ("PSE", "tech", "What is the effect of a new app feature on spending among users who would remain subscribers whether or not they got the feature?"),

    # 33 Individual treatment effect
    ("ITE", "health (sheet)", "What is the effect of smoking on this particular person?"),
    ("ITE", "education", "How much higher would Maria's SAT score have been if she had taken the prep course?"),
    ("ITE", "medicine", "How much would this specific patient's blood pressure differ on drug A versus drug B?"),
    ("ITE", "tech", "How much would this particular customer's spending change if we sent them a coupon versus not?"),
    ("ITE", "labor", "For this specific job seeker, how would their earnings next year differ if they completed the bootcamp versus if they didn't?"),

    # 34 Probability of necessity
    ("PN", "health (sheet)", "She smoked and got cancer. Would she have avoided it without smoking?"),
    ("PN", "occupational", "A worker was exposed to asbestos on the job and developed mesothelioma. What is the probability they would not have developed it without the exposure?"),
    ("PN", "education", "A student attended the remedial program and passed the exam. What is the probability they would have failed without the program?"),
    ("PN", "medicine", "A patient took the drug and suffered a liver injury. How likely is it that the injury would not have happened without the drug?"),
    ("PN", "tech", "A customer received a coupon and made a purchase. What is the probability they would not have bought anything without the coupon?"),

    # 35 Probability of sufficiency
    ("PS", "health (sheet)", "He didn't smoke and has no cancer. Would smoking have caused it?"),
    ("PS", "medicine", "A patient didn't take the drug and had no side effects. What is the probability they would have had side effects if they had taken it?"),
    ("PS", "agriculture", "A farmer didn't use the new fertilizer and didn't get a high yield. What is the probability that using it would have produced a high yield?"),
    ("PS", "labor", "An unemployed person didn't attend training and is still without a job. What is the probability that training would have gotten them a job?"),
    ("PS", "tech", "A user wasn't shown the upgrade banner and didn't upgrade. What is the probability they would have upgraded if they had seen it?"),

    # 36 Probability of necessity and sufficiency
    ("PNS", "health (sheet)", "What share of people would get cancer if they smoked but not if they didn't?"),
    ("PNS", "education", "What fraction of students would pass the exam if tutored but fail if not tutored?"),
    ("PNS", "medicine", "What share of patients would recover if given the drug but not recover without it?"),
    ("PNS", "tech", "What proportion of customers would buy if sent a coupon and not buy if not sent one?"),
    ("PNS", "labor", "What fraction of job seekers would find a job with training and would not find one without it?"),

    # 37 Causal interaction
    ("INTERACTION", "health (sheet)", "If we set both exposures, is smoking worse for people exposed to asbestos?"),
    ("INTERACTION", "education", "If we assign both tutoring and a free breakfast program, is the effect of setting both on test scores more than the sum of setting each alone?"),
    ("INTERACTION", "medicine", "If we could assign both a drug and a low-carb diet, does the drug's effect on blood sugar depend on whether the patient is also put on the diet?"),
    ("INTERACTION", "tech", "When we assign both a price discount and free shipping, is their joint effect on conversion different from the sum of their separate effects?"),
    ("INTERACTION", "agriculture", "If we control both fertilizer and irrigation, is fertilizer's effect on yield different when irrigation is also applied?"),

    # 38 Optimal treatment rule
    ("OPTIMAL_RULE", "health (sheet)", "Who should be offered a quit program to lower cancer risk the most?"),
    ("OPTIMAL_RULE", "education", "Based on student characteristics, which students should be assigned tutoring to maximize the overall graduation rate?"),
    ("OPTIMAL_RULE", "medicine", "Based on patient characteristics, who should receive the new drug to minimize overall mortality?"),
    ("OPTIMAL_RULE", "tech", "Which customers should we send discounts to in order to maximize total profit?"),
    ("OPTIMAL_RULE", "labor", "Which unemployed workers should be offered training to maximize overall employment?"),

    # 39 Path-specific effect
    ("PATH_SPECIFIC", "health (sheet)", "How much of smoking's effect acts through tar, but not through inflammation?"),
    ("PATH_SPECIFIC", "labor", "Training could raise earnings by improving skills or by expanding professional networks. How much of its effect works through skills but not through networks?"),
    ("PATH_SPECIFIC", "medicine", "How much of the drug's effect on survival works through lowering blood pressure, but not through reducing inflammation?"),
    ("PATH_SPECIFIC", "education", "A breakfast program might improve grades through attendance or through concentration. How much of its effect acts through attendance but not through concentration?"),
    ("PATH_SPECIFIC", "tech", "A redesign could raise sales through more ad clicks or through better search ranking. How much of its effect acts through ad clicks but not through search ranking?"),

    # 40 Separable effect
    ("SEPARABLE", "health (sheet)", "If we could remove only smoking's combustion component, which acts on cancer only through tar, how would cancer risk change?"),
    ("SEPARABLE", "medicine", "A drug has two components: one lowers blood pressure, and the other affects kidney function only through electrolyte levels. If we could give a version with only the first component, how would kidney outcomes change?"),
    ("SEPARABLE", "education", "An after-school program bundles tutoring with free meals, and the meals affect grades only through nutrition. If we could keep the tutoring but drop the meals, how would grades change?"),
    ("SEPARABLE", "medicine", "A chemotherapy drug kills tumor cells and, through a separate component, damages the heart. If a modified drug kept the tumor-killing component but removed the cardiotoxic one, how would mortality change?"),
    ("SEPARABLE", "tech", "A product update both speeds up the app and adds ads, and the ads affect retention only through session length. If we could ship the speed-up without the ads, how would retention change?"),
]
