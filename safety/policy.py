def authorize(action,human_approved=False):
 c={"close_hazard","remove_control","resume_operation","override_stop_work"}
 return human_approved if action in c else True