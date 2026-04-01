from agents.requirement_agent import requirement_agent
from agents.feature_agent import feature_agent
from agents.techstack_agent import techstack_agent
from agents.cost_agent import cost_agent
from agents.proposal_agent import proposal_agent

def run_pipeline(user_input):

    print("Running pipeline...")

    req = requirement_agent(user_input)
    print("Requirements done")

    feat = feature_agent(req)
    print("Features done")

    tech = techstack_agent(req)
    print("Tech stack done")

    cost = cost_agent(feat)
    print("Cost estimation done")

    proposal = proposal_agent(req, feat, tech, cost)
    print("Proposal generated")

    return {
        "requirements": req,
        "features": feat,
        "tech_stack": tech,
        "cost": cost,
        "proposal": proposal
    }

    except Exception as e:
    print("❌ ERROR:", str(e))
    return {"error": str(e)}