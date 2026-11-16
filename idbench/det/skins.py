"""Domain skins: column names, labels and units for every role, per domain.

A skin only renames and rescales. Each role is "column | label | loc | scale | decimals". The released value is
loc + scale * raw, rounded. A role without loc/scale is released as-is (binary flags, ids, shares). The outcome's
scale also rescales the released truth (except for PN, a probability).

Templates use {ROLE} placeholders. Recorded roles render as `column`. Hidden roles (U, W) render as their label.
{ROLE=x} renders the released value of raw value x.
"""

from __future__ import annotations

import re

import numpy as np
import pandas as pd

_RAW = {
    "clinical_medicine": dict(
        unit="patient", units="patients",
        setting="Records from the 9 hospitals of the (invented) Norvale Regional Health Service, 2019–2023.",
        X1="age|age in years|62|11|0", X2="female|female (1 = yes)", X3="creatinine|serum creatinine, mg/dL|1.0|0.25|2",
        P1="frailty_nurse|frailty score from the admission nurse|5|1.6|1",
        P2="frailty_physio|frailty score from the physiotherapy screen|5|1.6|1",
        R="risk_score|admission risk score|40|10|1", Z="invited|received an invitation letter (1 = yes)",
        Zc="km_to_clinic_inv|closeness to the nearest rehab clinic (higher = closer)|0|5|2",
        Z2="reminder|received the text-message reminder to exercise (1 = yes)",
        T="rehab|enrolled in cardiac rehabilitation (1 = yes)", L="bp_change|change in systolic BP at 6 weeks, mmHg|-4|6|1",
        M="exercise_hours|weekly exercise hours at 3 months|3|1.5|1",
        Ypre="fitness_base|fitness score at the earlier visit|50|8|1", Y="fitness_12m|fitness score at 12 months|50|8|1",
        Ybin="readmit_free|no readmission within 12 months (1 = yes)",
        U="patient's underlying physical resilience", W="patient's motivation to exercise",
        A="ward_adopted|ward adopted the program (1 = yes)", B="eligible|met the clinical criteria (1 = yes)",
        G="new_site|treated at a site that opened a rehab unit (1 = yes)", Tpre="rehab_before|in rehabilitation at the earlier visit (1 = yes)",
        S="in_trial|in the randomized trial (1) or the other sample (0)",
        D="sessions|rehabilitation sessions per month|0|2|1", Zd="km_inv|closeness to the clinic (higher = closer)|0|5|2",
        A1="drug_start|started the first-line drug (1 = yes)", L1="ldl_6w|LDL cholesterol at 6 weeks, mmol/L|3|0.5|2",
        A2="drug_add|added the second drug (1 = yes)", ARM="arm|randomized arm (1 = strategy, 0 = usual care)",
        cluster="ward", clusters="wards", V="ward_size_index|ward staffing index|0|1|2",
        SAT="coverage|assigned share of the ward vaccinated", EXPO="share_vacc_others|share of other ward patients vaccinated",
        punit="hospital", period="quarter", Dp="pathway|new discharge pathway in place (1 = yes)",
        Yp="los|mean length of stay, days|7|0.8|2",
    ),
    "public_health": dict(
        unit="adult", units="adults",
        setting="A district health surveillance cohort in the (invented) Kestrel Valley, 2018–2022.",
        X1="age|age in years|48|13|0", X2="smoker|current smoker (1 = yes)", X3="bmi|body-mass index|28|4|1",
        P1="diet_survey|diet-quality score from the food survey|50|9|0",
        P2="diet_diary|diet-quality score from the 3-day diary|50|9|0",
        R="hba1c|baseline HbA1c, %|6.0|0.3|2", Z="voucher|received a gym voucher by mail (1 = yes)",
        Zc="gym_access|gym access index (higher = closer, cheaper)|0|1|2",
        Z2="sms|enrolled in the step-count text reminders (1 = yes)",
        T="program|joined the lifestyle program (1 = yes)", L="sleep_change|change in sleep hours at 3 months|0|0.6|2",
        M="steps|daily steps at 6 months, thousands|7|1.5|1",
        Ypre="fpg_base|fasting glucose at the earlier screen, mg/dL|100|9|0", Y="fpg_24m|fasting glucose at 24 months, mg/dL|100|9|0",
        Ybin="normal_glucose|glucose back in the normal range at 24 months (1 = yes)",
        U="person's underlying metabolic health", W="person's habitual activity level",
        A="district_adopted|district adopted the program (1 = yes)", B="prediabetic|met the prediabetes criterion (1 = yes)",
        G="new_centre|lives where a new centre opened (1 = yes)", Tpre="program_before|in the program at the earlier screen (1 = yes)",
        S="in_trial|in the randomized trial (1) or the other sample (0)",
        D="sessions|program sessions attended per month|0|2|1", Zd="gym_access|gym access index|0|1|2",
        A1="coach|assigned a health coach (1 = yes)", L1="weight_change|weight change at 3 months, kg|0|1.5|1",
        A2="meal_plan|added a meal-replacement plan (1 = yes)", ARM="arm|randomized arm (1 = strategy, 0 = usual care)",
        cluster="village", clusters="villages", V="village_income|village income index|0|1|2",
        SAT="coverage|assigned share of the village offered bed nets", EXPO="share_nets_others|share of other households with a net",
        punit="county", period="year", Dp="sugar_tax|sugar tax in force (1 = yes)", Yp="obesity|obesity prevalence, %|30|1.5|2",
    ),
    "labor_public_econ": dict(
        unit="worker", units="workers",
        setting="Administrative records from the (invented) Marlow Employment Agency, 2016–2021.",
        X1="age|age in years|36|9|0", X2="degree|holds a degree (1 = yes)", X3="tenure|years in last job|5|3|1",
        P1="skill_test_a|numeracy test score|100|15|0", P2="skill_test_b|literacy test score|100|15|0",
        R="profile_score|caseworker profiling score|50|10|1", Z="letter|received an outreach letter (1 = yes)",
        Zc="office_access|travel-time index to the training centre (higher = easier)|0|1|2",
        Z2="job_alert|signed up for job-alert emails by lottery (1 = yes)",
        T="training|completed job training (1 = yes)", L="cert|certificates earned in the following year|1|0.7|1",
        M="applications|job applications in month 3|8|3|0",
        Ypre="earn_before|monthly earnings before, $|2200|400|0", Y="earn_after|monthly earnings 18 months later, $|2200|400|0",
        Ybin="employed|employed at 18 months (1 = yes)",
        U="worker's unrecorded ability", W="worker's job-search intensity",
        A="region_adopted|region adopted the subsidy (1 = yes)", B="long_unemployed|unemployed > 12 months (1 = yes)",
        G="new_office|served by a new training office (1 = yes)", Tpre="training_before|in training at the earlier record (1 = yes)",
        S="in_trial|in the randomized pilot (1) or the other sample (0)",
        D="hours|training hours per week|0|4|1", Zd="office_access|travel-time index|0|1|2",
        A1="counselling|received counselling (1 = yes)", L1="search_score|job-search score at 2 months|50|8|1",
        A2="wage_subsidy|received a wage subsidy (1 = yes)", ARM="arm|randomized arm (1 = strategy, 0 = control)",
        cluster="firm", clusters="firms", V="firm_size|firm size index|0|1|2",
        SAT="coverage|assigned share of staff offered training", EXPO="share_trained_others|share of co-workers trained",
        punit="state", period="year", Dp="min_wage_rise|minimum-wage rise in force (1 = yes)", Yp="teen_emp|teen employment rate, %|40|2|2",
    ),
    "education": dict(
        unit="student", units="students",
        setting="Student records from the (invented) Ashby Unified School District, 2017–2022.",
        X1="prior_gpa|GPA the year before|2.9|0.5|2", X2="frl|free or reduced-price lunch (1 = yes)",
        X3="attendance|attendance rate the year before, %|92|4|1",
        P1="teacher_rating|teacher rating of engagement|3|0.8|1", P2="self_report|self-reported engagement|3|0.8|1",
        R="placement|placement test score|60|12|0", Z="lottery_offer|offered a tutoring seat by lottery (1 = yes)",
        Zc="bus_access|bus-route access index (higher = easier)|0|1|2",
        Z2="parent_text|parents received weekly homework texts (1 = yes)",
        T="tutoring|attended tutoring (1 = yes)", L="absences|absences during the term|6|3|0",
        M="homework|weekly homework hours|4|1.5|1",
        Ypre="score_fall|fall test score|500|40|0", Y="score_spring|spring test score|500|40|0",
        Ybin="passed|passed the state exam (1 = yes)",
        U="student's unrecorded motivation", W="student's home study environment",
        A="school_adopted|school adopted the program (1 = yes)", B="grade_9|in grade 9 (1 = yes)",
        G="new_program|school opened a tutoring centre (1 = yes)", Tpre="tutoring_before|in tutoring in the fall (1 = yes)",
        S="in_trial|in the randomized pilot (1) or the other sample (0)",
        D="tutor_hours|tutoring hours per week|0|1|1", Zd="bus_access|bus-route access index|0|1|2",
        A1="summer_school|attended summer school (1 = yes)", L1="midterm|midterm score|70|8|0",
        A2="extra_tutor|got extra tutoring (1 = yes)", ARM="arm|randomized arm (1 = strategy, 0 = usual teaching)",
        cluster="classroom", clusters="classrooms", V="class_index|classroom resources index|0|1|2",
        SAT="coverage|assigned share of the class given laptops", EXPO="share_laptops_others|share of classmates with laptops",
        punit="district", period="year", Dp="reform|funding reform in force (1 = yes)", Yp="grad_rate|graduation rate, %|80|2|2",
    ),
    "political_science": dict(
        unit="voter", units="registered voters",
        setting="The voter file and canvass logs of the (invented) Calder County elections office, 2014–2022.",
        X1="age|age in years|47|15|0", X2="party_reg|registered with a party (1 = yes)", X3="years_reg|years registered|12|7|0",
        P1="interest_q1|political interest (survey item 1)|3|1|1", P2="interest_q2|political interest (survey item 2)|3|1|1",
        R="propensity|vendor turnout propensity score|50|12|1", Z="mailer|sent a mailer (1 = yes)",
        Zc="poll_access|polling-place access index (higher = closer)|0|1|2",
        Z2="peer_text|received a peer-to-peer text (1 = yes)",
        T="canvassed|spoke with a canvasser (1 = yes)", L="news_days|days following the news per week|3|1.2|1",
        M="knowledge|political knowledge score after the campaign|5|1.5|1",
        Ypre="engage_before|civic engagement index before|50|10|1", Y="engage_after|civic engagement index after|50|10|1",
        Ybin="voted|voted in the general election (1 = yes)",
        U="voter's unrecorded civic attachment", W="voter's social network",
        A="county_adopted|county adopted same-day registration (1 = yes)", B="young|aged under 30 (1 = yes)",
        G="new_site|precinct got an early-voting site (1 = yes)", Tpre="canvassed_before|canvassed in the earlier cycle (1 = yes)",
        S="in_trial|in the randomized experiment (1) or the other sample (0)",
        D="contacts|campaign contacts received|0|1.5|1", Zd="poll_access|polling-place access index|0|1|2",
        A1="call|received a phone call (1 = yes)", L1="intent|stated intention to vote (0–10)|6|1.2|1",
        A2="visit|received a door visit (1 = yes)", ARM="arm|randomized arm (1 = strategy, 0 = no contact)",
        cluster="household", clusters="households", V="hh_index|household turnout history index|0|1|2",
        SAT="coverage|assigned share of the household contacted", EXPO="share_contacted_others|share of other household members contacted",
        punit="state", period="election", Dp="vote_by_mail|universal vote-by-mail (1 = yes)", Yp="turnout|turnout, %|60|2|2",
    ),
    "sociology_crime_law": dict(
        unit="defendant", units="defendants",
        setting="Case files from the (invented) Brennick District Court, 2015–2021.",
        X1="age|age in years|31|9|0", X2="prior_record|has a prior conviction (1 = yes)", X3="charges|number of charges|2|0.8|0",
        P1="risk_officer|pretrial officer's risk rating|5|1.5|1", P2="risk_tool|algorithmic risk tool score|5|1.5|1",
        R="severity|offense severity points|20|5|1", Z="judge_lenient|assigned to a lenient courtroom (1 = yes)",
        Zc="judge_leniency|judge leniency index|0|1|2",
        Z2="mentor_offer|offered a peer mentor by lottery (1 = yes)",
        T="diversion|placed in the diversion program (1 = yes)", L="housing_moves|housing moves in the next year|1|0.7|1",
        M="employment_days|days employed in the next year|150|40|0",
        Ypre="stability_before|social stability index before|50|10|1", Y="stability_after|social stability index 2 years later|50|10|1",
        Ybin="no_rearrest|not rearrested within 2 years (1 = yes)",
        U="defendant's unrecorded social support", W="defendant's neighbourhood labour market",
        A="county_adopted|county adopted the reform (1 = yes)", B="nonviolent|nonviolent charge (1 = yes)",
        G="new_court|served by a new problem-solving court (1 = yes)", Tpre="diversion_before|in diversion at the earlier record (1 = yes)",
        S="in_trial|in the randomized pilot (1) or the other sample (0)",
        D="supervision|supervision contacts per month|0|2|1", Zd="judge_leniency|judge leniency index|0|1|2",
        A1="treatment_court|sent to treatment court (1 = yes)", L1="drug_test|share of clean drug tests at 3 months|0.7|0.1|2",
        A2="intensive|moved to intensive supervision (1 = yes)", ARM="arm|randomized arm (1 = strategy, 0 = standard)",
        cluster="block", clusters="city blocks", V="block_index|block disadvantage index|0|1|2",
        SAT="coverage|assigned share of the block's households visited", EXPO="share_visited_others|share of other households visited",
        punit="city", period="year", Dp="policy|new policing policy in force (1 = yes)", Yp="crime_rate|crime rate per 1,000|40|2|2",
    ),
    "psychology_behavior": dict(
        unit="participant", units="participants",
        setting="A wellbeing study run by the (invented) Halden Institute, 2019–2023.",
        X1="age|age in years|34|10|0", X2="student|currently a student (1 = yes)", X3="baseline_stress|perceived stress at intake|20|6|0",
        P1="stress_cortisol|morning cortisol (z)|0|1|2", P2="stress_hrv|heart-rate variability index|50|10|1",
        R="phq|depression screening score|10|4|1", Z="app_invite|invited to the app (1 = yes)",
        Zc="clinic_access|clinic access index (higher = easier)|0|1|2",
        Z2="buddy|assigned a practice buddy by lottery (1 = yes)",
        T="therapy|completed the therapy course (1 = yes)", L="sleep|sleep quality at 4 weeks|5|1.2|1",
        M="practice_min|daily practice minutes at 8 weeks|15|5|0",
        Ypre="wellbeing_before|wellbeing score at intake|50|9|1", Y="wellbeing_after|wellbeing score at 6 months|50|9|1",
        Ybin="remission|in remission at 6 months (1 = yes)",
        U="participant's unrecorded resilience", W="participant's daily routine",
        A="site_adopted|site offered the course (1 = yes)", B="eligible|met the eligibility criteria (1 = yes)",
        G="new_site|served by a newly opened site (1 = yes)", Tpre="therapy_before|in therapy at intake (1 = yes)",
        S="in_trial|in the randomized trial (1) or the other sample (0)",
        D="sessions|therapy sessions per month|0|1.5|1", Zd="clinic_access|clinic access index|0|1|2",
        A1="cbt|started CBT (1 = yes)", L1="symptom_4w|symptom score at 4 weeks|12|3|1",
        A2="medication|added medication (1 = yes)", ARM="arm|randomized arm (1 = strategy, 0 = waitlist)",
        cluster="team", clusters="workplace teams", V="team_index|team climate index|0|1|2",
        SAT="coverage|assigned share of the team offered the course", EXPO="share_trained_others|share of teammates trained",
        punit="region", period="quarter", Dp="campaign|awareness campaign running (1 = yes)", Yp="help_seeking|help-seeking rate, %|20|1.5|2",
    ),
    "business_platforms": dict(
        unit="customer", units="customers",
        setting="Account data from the (invented) online marketplace Tallow, 2020–2023.",
        X1="tenure_months|months since sign-up|24|10|0", X2="mobile|uses the mobile app mainly (1 = yes)",
        X3="prior_orders|orders in the previous year|12|5|0",
        P1="engage_clicks|click-engagement index|50|10|1", P2="engage_time|time-on-site index|50|10|1",
        R="loyalty_pts|loyalty points|1000|200|0", Z="promo_email|received a promo email (1 = yes)",
        Zc="ad_exposure|ad-exposure index|0|1|2",
        Z2="push|received a push notification by lottery (1 = yes)",
        T="premium|subscribed to premium (1 = yes)", L="support_tickets|support tickets in month 1|1|0.8|1",
        M="sessions|app sessions per week at month 3|5|2|1",
        Ypre="spend_before|monthly spend before, $|80|20|1", Y="spend_after|monthly spend 6 months later, $|80|20|1",
        Ybin="retained|still active at 6 months (1 = yes)",
        U="customer's unrecorded purchase intent", W="customer's browsing habit",
        A="market_adopted|market launched the feature (1 = yes)", B="eligible|eligible account type (1 = yes)",
        G="new_market|market where premium launched mid-period (1 = yes)", Tpre="premium_before|premium at the earlier record (1 = yes)",
        S="in_trial|in the A/B test (1) or the other sample (0)",
        D="discount|discount offered, %|0|5|1", Zd="ad_exposure|ad-exposure index|0|1|2",
        A1="welcome_offer|got a welcome offer (1 = yes)", L1="first_month|spend in month 1, $|50|10|1",
        A2="second_offer|got a follow-up offer (1 = yes)", ARM="arm|randomized arm (1 = strategy, 0 = control)",
        cluster="team_account", clusters="team accounts", V="team_size|team size index|0|1|2",
        SAT="coverage|assigned share of seats upgraded", EXPO="share_upgraded_others|share of other seats upgraded",
        punit="market", period="month", Dp="fee_change|new fee schedule (1 = yes)", Yp="gmv|gross sales index|100|3|2",
    ),
    "environment_agriculture_energy": dict(
        unit="farm", units="farms",
        setting="Survey and extension records from the (invented) Oreth River Basin, 2016–2022.",
        X1="farm_size|farm size, ha|12|4|1", X2="irrigated|irrigated (1 = yes)", X3="soil_ph|soil pH|6.5|0.5|2",
        P1="soil_index_a|soil-quality index (lab test)|50|10|1", P2="soil_index_b|soil-quality index (satellite)|50|10|1",
        R="slope_score|erosion-risk score|30|8|1", Z="extension_visit|visited by an extension agent (1 = yes)",
        Zc="road_access|road access index (higher = closer)|0|1|2",
        Z2="sms_tips|received SMS farming tips by lottery (1 = yes)",
        T="cover_crop|planted cover crops (1 = yes)", L="labour_days|extra labour days that season|5|2|0",
        M="soil_moisture|soil moisture index mid-season|30|5|1",
        Ypre="yield_before|maize yield the earlier season, t/ha|5|0.8|2", Y="yield_after|maize yield, t/ha|5|0.8|2",
        Ybin="above_target|yield above the district target (1 = yes)",
        U="farm's unrecorded land quality", W="local rainfall pattern",
        A="district_adopted|district adopted the subsidy (1 = yes)", B="smallholder|smallholder (1 = yes)",
        G="new_coop|joined a newly formed cooperative (1 = yes)", Tpre="cover_before|cover crops the earlier season (1 = yes)",
        S="in_trial|in the randomized trial (1) or the other sample (0)",
        D="fertilizer|fertilizer applied, bags per ha|0|1|1", Zd="road_access|road access index|0|1|2",
        A1="seed|adopted the improved seed (1 = yes)", L1="germination|germination rate at 3 weeks|0.8|0.06|2",
        A2="topdress|applied top-dressing (1 = yes)", ARM="arm|randomized arm (1 = strategy, 0 = control)",
        cluster="village", clusters="villages", V="village_index|village market access index|0|1|2",
        SAT="coverage|assigned share of farms given seed", EXPO="share_seed_others|share of other farms with the seed",
        punit="province", period="year", Dp="carbon_price|carbon price in force (1 = yes)", Yp="emissions|emissions index|100|3|2",
    ),
    "development_urban_transport": dict(
        unit="household", units="households",
        setting="A panel survey of households in the (invented) city of Velmora, 2017–2023.",
        X1="hh_size|household size|4|1.5|0", X2="owns_home|owns the home (1 = yes)", X3="head_educ|years of schooling of the head|9|3|0",
        P1="asset_index|asset index (survey)|0|1|2", P2="housing_index|housing-quality index (inspection)|0|1|2",
        R="poverty_score|proxy-means poverty score|40|10|1", Z="sms_offer|received an SMS offer (1 = yes)",
        Zc="station_dist_inv|closeness to the nearest transit station|0|1|2",
        Z2="savings_nudge|offered a savings nudge by lottery (1 = yes)",
        T="transfer|received the cash transfer (1 = yes)", L="debt_change|change in debt, $100s|0|1|1",
        M="savings|savings at 6 months, $100s|5|2|1",
        Ypre="consumption_before|monthly consumption before, $|300|60|0", Y="consumption_after|monthly consumption a year later, $|300|60|0",
        Ybin="above_poverty|above the poverty line a year later (1 = yes)",
        U="household's unrecorded earning potential", W="household's informal support network",
        A="ward_adopted|ward joined the program (1 = yes)", B="female_head|female-headed (1 = yes)",
        G="new_line|ward got a new bus line (1 = yes)", Tpre="transfer_before|received transfers at the earlier round (1 = yes)",
        S="in_trial|in the randomized pilot (1) or the other sample (0)",
        D="transfer_amt|monthly transfer, $10s|0|2|1", Zd="station_access|transit access index|0|1|2",
        A1="microloan|took a microloan (1 = yes)", L1="business_income|business income at 3 months, $10s|20|5|1",
        A2="training|joined business training (1 = yes)", ARM="arm|randomized arm (1 = strategy, 0 = control)",
        cluster="neighbourhood", clusters="neighbourhoods", V="nbhd_index|neighbourhood income index|0|1|2",
        SAT="coverage|assigned share of households given transfers", EXPO="share_transfer_others|share of neighbours given transfers",
        punit="city", period="year", Dp="brt|bus rapid transit open (1 = yes)", Yp="commute|mean commute, min|35|1.5|2",
    ),
}

DOMAINS = list(_RAW)

# role in the archetype -> key in the skin
ROLE_KEY = {
    "xs": {"Z": "Z", "Y": "Y"}, "dose": {"Z": "Zd", "D": "D"},
    "seq": {"R": "ARM"}, "cluster": {}, "panel": {"D": "Dp", "Y": "Yp"},
}
HIDDEN_ROLES = {"U", "W"}
NOUNS = {"unit", "units", "cluster", "clusters", "period", "punit", "punits", "setting"}


TEXT_DEFAULTS = {
    "R_TEXT": "{R} is a score computed at enrolment; {units} with {R} at or above {R=0} are flagged for priority.",
    "Z_TEXT": "{Z} records whether the {unit} received an invitation encouraging {T}.",
    "ZC_TEXT": "{Z} measures how easy it was for the {unit} to get {T}; it varies continuously across {units}.",
    "Z2_TEXT": "{Z2} records whether the {unit} received a separate reminder aimed at {M}, assigned by a separate lottery.",
}
STORY_TEXT = {"R_TEXT": "R_text", "Z_TEXT": "Z_text", "ZC_TEXT": "Zc_text", "Z2_TEXT": "Z2_text"}
XS_BASE = {"X1", "X2", "X3", "T", "Y", "U", "W"}


def _story_raw(sid: str, arche: str, k: dict) -> tuple[dict, dict]:
    """A story's roles in the skin format. For xs, only the roles the world releases (plus its extras)."""
    from .stories import BY_ID
    s = BY_ID[sid]
    roles = dict(s["roles"])
    raw = {"unit": s["unit"], "units": s["units"], "setting": s["setting"]}
    if arche == "xs":
        if k.get("z_kind") == "cont" and "Zc" in roles:
            roles["Z"] = roles["Zc"]
        samp = {"transport": "S_tr", "surrogate": "S_sur", "pn": "S_pn"}.get(k.get("sample"))
        if samp:
            roles["S"] = roles[samp]
        if k.get("y_binary") and "Ybin" in roles:
            roles["Y"] = roles["Ybin"]
        rel = set(k.get("released", roles)) | XS_BASE
        roles = {r: v for r, v in roles.items() if r in rel}
        roles.update(k.get("extra_roles", {}))
    elif arche == "dose":
        roles["Z"] = roles.pop("Zd")
    raw.update(roles)
    if arche == "panel":
        raw["punit"], raw["punits"] = roles["punit"], s["units"]
    raw.setdefault("cluster", roles.get("cluster", "cluster"))
    raw.setdefault("clusters", raw["cluster"] + "s")
    raw.setdefault("punit", s["unit"])
    raw.setdefault("period", "period")
    return raw, s["text"]


class Skin:
    def __init__(self, domain: str, arche: str, k: dict | None = None):
        self.domain, self.arche, self.k = domain, arche, k or {}
        self.shift: dict[str, float] = {}
        self.story = domain not in _RAW
        if self.story:
            raw, self.texts = _story_raw(domain, arche, self.k)
            from .stories import BY_ID
            self.q = BY_ID[domain].get("q", {})
        else:
            raw, self.texts = _RAW[domain], {}
        self.roles: dict[str, dict] = {}
        for key, val in raw.items():
            if key in NOUNS:
                continue
            parts = val.split("|")
            r = {"col": parts[0], "label": parts[1] if len(parts) > 1 else parts[0]}
            if len(parts) >= 5:
                r.update(loc=float(parts[2]), scale=float(parts[3]), dec=int(parts[4]))
            self.roles[key] = r
        remap = {} if self.story else dict(ROLE_KEY[arche])
        if arche == "panel" and self.story:
            remap = {"D": "Dp", "Y": "Yp"}
        if arche == "seq" and self.story:
            remap = {}
        if arche == "xs" and not self.story:
            if self.k.get("z_kind") == "cont":
                remap["Z"] = "Zc"
            if self.k.get("y_binary"):
                remap["Y"] = "Ybin"
        for role, key in remap.items():
            self.roles[role] = self.roles[key]
        if arche == "panel":
            self.roles["unit"] = {"col": raw["punit"], "label": raw["punit"]}
            self.roles["period"] = {"col": raw["period"], "label": raw["period"]}
            self.noun, self.nouns = raw["punit"], raw.get("punits", raw["punit"] + "s")
        else:
            self.noun, self.nouns = raw["unit"], raw["units"]
        if arche == "cluster":
            self.roles["cluster"] = {"col": raw["cluster"] + "_id", "label": raw["cluster"]}
        if arche == "seq":
            self.roles["R"] = self.roles["ARM"]
        if "Ypre" in self.roles or not self.story:
            self.roles["Ypre"] = {**self.roles.get("Ypre", {}), **{kk: v for kk, v in self.roles["Y"].items()
                                                                    if kk in ("loc", "scale", "dec")}}
        self.setting = raw["setting"]
        self.cluster_noun = raw["cluster"]

    # ---- values
    def y_scale(self) -> float:
        return float(self.roles["Y"].get("scale", 1.0))

    def value(self, role: str, raw: float) -> str:
        r = self.roles[role]
        if "scale" not in r:
            return f"{raw:g}"
        return f"{r['loc'] + r['scale'] * raw + self.shift.get(role, 0.0):.{max(r['dec'], 1)}f}"

    def release(self, d: pd.DataFrame, id_name: str | None = "id") -> pd.DataFrame:
        """Rename and rescale. A positive quantity (loc > 0) that the simulation pushed below zero is shifted up
        so its minimum is 0; a shift changes no effect. The outcome and its earlier measurement share one shift.
        The cutoff score is never shifted (its cutoff value is part of the design)."""
        self.shift = {}
        for c in d.columns:
            r = self.roles.get(c)
            if c in ("R", "Ypre") or r is None or "scale" not in r or r["loc"] <= 0:
                continue
            if c in ("Y", "Ypre") and self.k.get("y_binary"):
                continue
            cols = [x for x in (("Y", "Ypre") if c == "Y" else (c,)) if x in d]
            lo = min(float((r["loc"] + r["scale"] * d[x].astype(float)).min()) for x in cols)
            if lo < 0:
                sh = float(np.ceil(-lo / 10 ** -r["dec"]) * 10 ** -r["dec"]) if r["dec"] else float(np.ceil(-lo))
                for x in cols:
                    self.shift[x] = sh
        out = pd.DataFrame(index=d.index)
        if id_name:
            out[id_name] = np.arange(1, len(d) + 1)
        for c in d.columns:
            r = self.roles.get(c)
            if r is None:
                out[c] = d[c]
                continue
            x = d[c].astype(float)
            if "scale" in r and not (c in ("Y", "Ypre") and self.k.get("y_binary")):
                x = (r["loc"] + r["scale"] * x + self.shift.get(c, 0.0)).round(r["dec"])
            elif x.dropna().isin([0.0, 1.0]).all():
                x = x.astype("Int64")
            out[r["col"]] = x
        return out

    # ---- text
    def fill(self, text: str) -> str:
        for token, key in STORY_TEXT.items():  # story-specific wording for the cutoff and instrument sentences
            if "{" + token + "}" in text:
                text = text.replace("{" + token + "}", self.texts.get(key, TEXT_DEFAULTS[token]))

        def one(m):
            role, val = m.group(1), m.group(2)
            if role == "units":
                return self.nouns
            if role == "unit":
                return self.noun
            if role == "cluster" and val is None:
                return self.cluster_noun
            if role == "period" and val is None:
                return self.roles["period"]["label"]
            if role == "Rw":
                return f"{self.roles['R']['scale'] * self.k.get('flat_w', 0):g}"
            if role not in self.roles:
                return m.group(0)
            if val is not None:
                return self.value(role, float(val))
            if role in HIDDEN_ROLES:
                lab = self.roles[role]["label"].replace("unrecorded ", "")
                return lab if lab.startswith("the ") else "the " + lab
            return f"`{self.roles[role]['col']}`"
        text = re.sub(r"\{(\w+):(q|lab)\}", lambda m: self.phrase(m.group(1), m.group(2)), text)
        text = re.sub(r"\{(\w+)(?:=([-\d.]+))?\}", one, text)
        # generic nouns in the templates -> the domain's nouns (column names in backticks are left alone)
        parts = text.split("`")
        for i in range(0, len(parts), 2):
            parts[i] = re.sub(r"\bunits\b", self.nouns, parts[i])
            parts[i] = re.sub(r"\bunit\b", self.noun, parts[i])
        text = "`".join(parts)
        return text[0].upper() + text[1:] if text else text

    def phrase(self, role: str, kind: str = "q") -> str:
        """Natural wording for a causal question: the story's hand-written phrase (treatment, subgroup, instrument
        event, group), else the variable's label without units or the 1 = yes flag."""
        q = getattr(self, "q", {})
        key = "T" if role in ("T", "D") and "T" in q else role
        if kind == "q" and key in q:
            return q[key]
        r = self.roles.get(role)
        if r is None:
            return "{" + role + "}"
        lab = re.sub(r"\s*\(1 = yes\)", "", r["label"])
        lab = lab.split(", ")[0] if "scale" in r else lab
        if kind == "lab" or "scale" not in r:
            return lab
        return lab if lab.startswith(("the ", "a ", "an ")) else "the " + lab

    def dictionary(self, cols: list[str]) -> list[tuple[str, str]]:
        return [(self.roles[c]["col"], self.roles[c]["label"]) for c in cols if c in self.roles]
