import api from "./api";




// =====================================
// ANALYST ASSIGNMENT / WORKFLOW
// =====================================



// Get assigned analyst tasks

export const getAnalystTasks = async()=>{


    const response = await api.get(

        "/analyst-review/"

    );


    return response.data;


};







// Get specific review

export const getAnalystReview = async(reviewId)=>{


    const response = await api.get(

        `/analyst-review/${reviewId}`

    );


    return response.data;


};









// =====================================
// ESG / FINANCIAL ASSESSMENT REVIEW
// =====================================



// Start assessment review

export const startAssessmentReview = async(reviewId)=>{


    const response = await api.put(

        `/analyst-assessment/${reviewId}/start`

    );


    return response.data;


};









// Approve assessment

export const approveAssessment = async(reviewId)=>{


    const response = await api.put(

        `/analyst-assessment/${reviewId}/approve`

    );


    return response.data;


};









// Reject assessment

export const rejectAssessment = async(reviewId)=>{


    const response = await api.put(

        `/analyst-assessment/${reviewId}/reject`

    );


    return response.data;


};









// =====================================
// ANALYST UPDATE
// =====================================



// Update analyst remarks/status

export const updateAnalystStatus = async(

    reviewId,

    data

)=>{


    const response = await api.put(

        `/analyst-update/${reviewId}`,

        data

    );


    return response.data;


};









// Add analyst comments

export const addAnalystComment = async(

    reviewId,

    comment

)=>{


    const response = await api.post(

        `/analyst-update/${reviewId}/comment`,

        {

            comment

        }

    );


    return response.data;


};