package com.society.foundperson.api

import okhttp3.MultipartBody
import okhttp3.RequestBody
import okhttp3.ResponseBody
import retrofit2.Response
import retrofit2.http.Multipart
import retrofit2.http.POST
import retrofit2.http.Part

interface ApiService {
    @Multipart
    @POST("api/report-found")
    suspend fun uploadFoundPerson(
        @Part image: MultipartBody.Part,
        @Part("lat") lat: RequestBody,
        @Part("lon") lon: RequestBody,
        @Part("reporter_name") reporterName: RequestBody,
        @Part("reporter_contact") reporterContact: RequestBody
    ): Response<UploadResponse>
}

data class UploadResponse(
    val success: Boolean,
    val message: String,
    val matches_found: Int,
    val matches: List<MatchData> = emptyList(),
    val error: String? = null
)

data class MatchData(
    val path: String,
    val confidence: Double
)
