
/**
 * @name Detect use of eval()
 * @description Detects calls to Python's eval() function.
 * @kind problem
 * @id py/custom-eval-usage
 * @problem.severity warning
 * @precision medium
 * @tags security
 */

import python

from Call call, Name name
where
    call.getFunc() = name and
    name.getId() = "eval"
select call,
    "Avoid using eval(); it can execute dynamically supplied code."
