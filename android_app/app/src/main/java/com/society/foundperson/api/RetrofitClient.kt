package com.society.foundperson.api

import okhttp3.OkHttpClient
import okhttp3.logging.HttpLoggingInterceptor
import retrofit2.Retrofit
import retrofit2.converter.gson.GsonConverterFactory
import java.util.concurrent.TimeUnit

object RetrofitClient {
    // CHANGE THIS TO YOUR SERVER IP
    private const val BASE_URL = "http://192.168.1.100:5000/"
    
    private var apiService: ApiService? = null
    
    fun getInstance(): ApiService {
        if (apiService == null) {
            val loggingInterceptor = HttpLoggingInterceptor().apply {
                level = HttpLoggingInterceptor.Level.BODY
            }
            
            val httpClient = OkHttpClient.Builder()
                .addInterceptor(loggingInterceptor)
                .connectTimeout(30, TimeUnit.SECONDS)
                .readTimeout(30, TimeUnit.SECONDS)
                .writeTimeout(30, TimeUnit.SECONDS)
                .build()
            
            val retrofit = Retrofit.Builder()
                .baseUrl(BASE_URL)
                .addConverterFactory(GsonConverterFactory.create())
                .client(httpClient)
                .build()
            
            apiService = retrofit.create(ApiService::class.java)
        }
        return apiService!!
    }
    
    // For testing, you can change the base URL
    fun setBaseUrl(url: String) {
        apiService = null  // Reset to force recreation with new URL
    }
}
