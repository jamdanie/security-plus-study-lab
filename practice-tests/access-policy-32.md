# Access policy 32

Six original questions for partial SY0-701 4.6 practice. Use the [policy game](../resources/access-policy-game.md) first. This is a focused drill, not a weighted mock exam.

For questions 2–5, all requests authenticated. Allow only operator + managed device + matching rack + read action + policy hour at least 9 and less than 17. Unknown required values cause denial. No other grants apply.

## Questions

1. What is the authorization question?

   A. Did this identity successfully sign in?
   B. May this identity perform this action on this resource?
   C. Is the username spelled correctly?

2. All conditions pass except that device status is unknown. What follows?

   A. Allow because sign-in succeeded.
   B. Assume managed because the role is operator.
   C. Deny under the supplied missing-attribute rule.

3. Every other condition passes at exactly 17:00. What follows?

   A. Deny because the upper boundary excludes 17:00.
   B. Allow because all time boundaries are inclusive.
   C. Allow because time is never an authorization attribute.

4. A request to read R1 is allowed. The next request asks to read R2, but the assigned rack is still R1. What follows?

   A. Earlier access covers every rack.
   B. Deny the new request because the resource condition fails.
   C. Resetting the password is the only possible decision.

5. Every other condition passes, but the action is write. What follows?

   A. Allow because read and write are equivalent.
   B. Allow because the requester is an operator.
   C. Deny because the allowed action is read.

6. An application hides its edit button but does not check permission when the service receives an edit request. What is missing?

   A. Authorization enforcement at the service handling the request
   B. Another decorative button
   C. A rack power calculation

<details>
<summary>Answers and reasoning</summary>

1. **B.** Authorization concerns permission for the operation and resource. A concerns authentication. C is not the requested permission decision.
2. **C.** The exercise explicitly denies unknown required values. A ignores authorization conditions. B invents device evidence from role membership.
3. **A.** The rule is hour < 17. B changes the supplied boundary. C contradicts the stated policy and the use of environment attributes.
4. **B.** Re-evaluate the requested resource. A expands one allow decision beyond its scope. C addresses a credential rather than the rack mismatch.
5. **C.** Write does not meet the read-only action condition. A collapses distinct operations. B ignores the other required conditions.
6. **A.** Interface visibility does not enforce the service's permission decision. B changes appearance. C concerns a different technical requirement.

</details>

Score one point per correct answer, out of six. Review correct guesses too. Name the missed condition, then change one fact and decide again.

[Concepts and sources](../concepts/access-policy-decisions.md) · [Worksheet](../labs/55-access-policy/README.md) · [Practice directory](README.md)
